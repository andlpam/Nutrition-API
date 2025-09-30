import { z } from 'zod';
import { getEnumValues } from './utils';
import type { AllEnums } from './enumsSchemas';

// It takes the dynamic enums as an argument to build its validators.
export function createFoodSchemas(enums: AllEnums) {
    // NOTE: 'FoodType' was in your Pydantic models but not your enums endpoint.
    // I've added a placeholder. You may need to add it to your FastAPI enum endpoint.
    const FoodTypeEnum = z.enum(getEnumValues(enums.FoodType));
    const AllergensEnum = z.enum(getEnumValues(enums.Allergens));
    const FoodPreferencesEnum = z.enum(getEnumValues(enums.LabelsForPreferencesOrDislikes));

    const ServingSchema = z.object({
        serving_id: z.number(),
        serving_description: z.string(),
        serving_url: z.url().optional().nullable(),
        metric_serving_amount: z.number().optional().nullable(),
        metric_serving_unit: z.string().optional().nullable(),
        number_of_units: z.number().optional().nullable(),
        measurement_description: z.string().optional().nullable(),
        calories: z.number().optional().nullable(),
        carbohydrate: z.number().optional().nullable(),
        protein: z.number().optional().nullable(),
        fat: z.number().optional().nullable(),
        saturated_fat: z.number().optional().nullable(),
        polyunsaturated_fat: z.number().optional().nullable(),
        monounsaturated_fat: z.number().optional().nullable(),
        trans_fat: z.number().optional().nullable(),
        cholesterol: z.number().optional().nullable(),
        sodium: z.number().optional().nullable(),
        potassium: z.number().optional().nullable(),
        fiber: z.number().optional().nullable(),
        sugar: z.number().optional().nullable(),
        added_sugars: z.number().optional().nullable(),
        vitamin_a: z.number().optional().nullable(),
        vitamin_c: z.number().optional().nullable(),
        vitamin_d: z.number().optional().nullable(),
        calcium: z.number().optional().nullable(),
        iron: z.number().optional().nullable(),
    });

    const FoodImageSchema = z.object({
        image_url: z.url(),
        image_type: z.number(),
    });

    const AttributeSchema = z.object({
        id: z.number(),
        name: z.union([AllergensEnum, FoodPreferencesEnum]), // Validates against two possible enums
        value: z.string(), // Corresponds to ValuesFatSecret
    });
    
    const BaseFoodSchema = z.object({
        food_id: z.number(),
        food_name: z.string(),
        food_type: FoodTypeEnum, // ✨ Validated with dynamic enum
        food_url: z.url(),
    });

    const FoodDetailsSchema = BaseFoodSchema.extend({
        food_sub_categories: z.object({ food_sub_category: z.array(z.string()) }).optional(),
        food_images: z.object({ food_image: z.array(FoodImageSchema) }).optional(),
        food_attributes: z.object({
            allergens: z.object({ allergen: z.array(AttributeSchema) }),
            preferences: z.object({ preference: z.array(AttributeSchema) })
        }).optional(),
        servings: z.object({ serving: z.array(ServingSchema) }).optional(),
    });

    return {
        FoodDetailsSchema,
        ServingSchema,
        AttributeSchema,
        FoodImageSchema
    };
}