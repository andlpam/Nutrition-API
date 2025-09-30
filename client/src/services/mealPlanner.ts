import { z } from 'zod';
import apiClient from "./apiClient";
import { UserParametersInput, UserParametersInputSchema } from '../schemas/userSchemas';
import { createMealPlannerSchemas } from '../schemas/mealPlannerSchemas';
import { createFoodSchemas } from '../schemas/foodSchemas';
import { getAllEnums } from './enums'; // Assuming this is the correct path

//================================================================================
// DYNAMIC SCHEMA CREATION & CACHING
//================================================================================

// This holds the promise, ensuring the async schema creation only runs ONCE.
let schemasPromise: Promise<{
    MealPlanResponseSchema: z.ZodType<any>;
}> | null = null;

/**
 * An internal function to asynchronously create and cache the dynamic Zod schemas.
 * Throws an error if enums cannot be fetched.
 */
function getDynamicSchemas() {
    if (!schemasPromise) {
        schemasPromise = (async () => {
            const enums = await getAllEnums();
            // Handle the case where enums might be null
            if (!enums) {
                throw new Error("Fatal: Could not fetch enums from the server to build validation schemas.");
            }
            const foodSchemas = createFoodSchemas(enums);
            const { MealPlanResponseSchema } = createMealPlannerSchemas(enums, foodSchemas);
            return { MealPlanResponseSchema };
        })();
    }
    return schemasPromise;
}

//================================================================================
// SERVICE IMPLEMENTATION
//================================================================================

// Define a clean type alias for the data we expect to return on success.
// This makes the function signature much more readable.
type MealPlanResponseData = z.infer<Awaited<ReturnType<typeof getDynamicSchemas>>['MealPlanResponseSchema']>;

// Define a structured return type for our service function.
type ServiceResponse<T> = {
    success: boolean;
    data: T | null;
    error?: {
        message: string;
        details?: any;
    };
};

/**
 * Generates a personalized nutrition plan by calling the backend service.
 * This function is robust, providing type safety for inputs, validation for outputs,
 * and structured error handling.
 *
 * @param preferences - The user's parameters, matching the UserParametersInput schema.
 * @returns A promise that resolves to a ServiceResponse object.
 */
export const generateMealPlan = async (
    preferences: UserParametersInput
): Promise<ServiceResponse<MealPlanResponseData>> => { // <-- Clean, simple return type
    
    // 1. Validate the input data *before* sending it to the API.
    const validationResult = UserParametersInputSchema.safeParse(preferences);
    if (!validationResult.success) {
        console.error("Invalid user preferences provided:", validationResult.error.flatten());
        return {
            success: false,
            data: null,
            error: {
                message: "Invalid input data provided.",
                details: validationResult.error.flatten(),
            },
        };
    }

    try {
        // 2. Fetch the dynamic Zod schemas. This is cached and will be instant after the first call.
        const { MealPlanResponseSchema } = await getDynamicSchemas();

        // 3. Make the API call.
        const response = await apiClient.post("/api/v1/nutrition-plan/generate", validationResult.data);
        
        // 4. Validate the data received from the server.
        const parsedResponse = MealPlanResponseSchema.safeParse(response.data);

        if (!parsedResponse.success) {
            console.error("Invalid API response structure:", parsedResponse.error.flatten());
            return {
                success: false,
                data: null,
                error: {
                    message: "The server returned data in an unexpected format.",
                    details: parsedResponse.error.flatten(),
                },
            };
        }

        // 5. Return a structured success response.
        return {
            success: true,
            data: parsedResponse.data,
        };

    } catch (err: any) {
        // 6. Catch errors from the API call OR from getDynamicSchemas (e.g., if enums failed to fetch).
        console.error("API call or schema generation failed:", err.response?.data || err.message);
        return {
            success: false,
            data: null,
            error: {
                message: err.message || "An error occurred while communicating with the server.",
                details: err.response?.data || null,
            },
        };
    }
};
