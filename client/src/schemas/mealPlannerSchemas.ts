import { z } from 'zod';
import { getEnumValues } from './utils';
import type { AllEnums } from './enumsSchemas';
import type { createFoodSchemas } from './foodSchemas';

// Infer the return type from the food schema creator function
type FoodSchemas = ReturnType<typeof createFoodSchemas>;

// This function constructs all schemas related to meal planning.
// It depends on both the dynamic enums and the pre-constructed food schemas.
export function createMealPlannerSchemas(enums: AllEnums, foodSchemas: FoodSchemas) {
    const { FoodDetailsSchema } = foodSchemas;

    const NutrientInfoSchema = z.object({
        label: z.string().optional(),
        quantity: z.number().optional(),
        unit: z.string().optional(),
    });

    const RecipeImageSchema = z.object({
        url: z.url().optional(),
        width: z.number().refine(val => Object.values(enums.ImagesMeasurements).includes(val)).optional(),
        height: z.number().refine(val => Object.values(enums.ImagesMeasurements).includes(val)).optional(),
    });

    type DigestEntry = { label?: string; tag?: string; schemaOrgTag?: string; total?: number; hasRdi?: boolean; daily?: number; unit?: string; sub?: DigestEntry[]; };
    
    const DigestEntrySchema: z.ZodType<DigestEntry> = z.lazy(() => z.object({
        label: z.string().optional(),
        tag: z.string().optional(),
        schemaOrgTag: z.string().optional(),
        total: z.number().optional(),
        hasRdi: z.boolean().optional(),
        daily: z.number().optional(),
        unit: z.string().optional(),
        sub: z.array(DigestEntrySchema).optional(),
    }));
    
    const IngredientSchema = z.object({
        text: z.string().optional(),
        quantity: z.number().optional(),
        measure: z.string().optional(),
        food: z.union([z.string(), FoodDetailsSchema]).optional(),
        weight: z.number().optional(),
        foodId: z.string().optional(),
    });

    const DietLabelEnum = z.enum(getEnumValues(enums.DietLabel));
    const HealthLabelEnum = z.union([
        z.enum(getEnumValues(enums.LabelsForAllergens)),
        z.enum(getEnumValues(enums.LabelsForIntolerances)),
        z.enum(getEnumValues(enums.LabelsForPreferencesOrDislikes)),
        z.enum(getEnumValues(enums.DietaryApproach)),
    ]);
    const CautionLabelEnum = z.enum(getEnumValues(enums.CautionLabel));
    const Co2EmissionsEnum = z.enum(getEnumValues(enums.Co2Emissions));
    const CuisineTypeEnum = z.enum(getEnumValues(enums.CuisineType));
    const MealTypeEnum = z.enum(getEnumValues(enums.MealType));
    const DishTypeEnum = z.enum(getEnumValues(enums.DishType));

    const RecipeSchema = z.object({
        uri: z.string().optional(),
        label: z.string().optional(),
        image: z.url().optional(),
        images: z.record(z.enum(getEnumValues(enums.ImagesSizes)), RecipeImageSchema).optional(),
        source: z.string().optional(),
        url: z.url().optional(),
        shareAs: z.string().optional(),
        yield: z.number().optional(),
        dietLabels: z.array(DietLabelEnum).optional(),
        healthLabels: z.array(HealthLabelEnum).optional(),
        cautions: z.array(CautionLabelEnum).optional(),
        ingredientLines: z.array(z.string()).optional(),
        ingredients: z.array(IngredientSchema).optional(),
        calories: z.number().optional(),
        glycemicIndex: z.number().optional(),
        inflammatoryIndex: z.number().optional(),
        totalCo2Emissions: z.number().optional(),
        co2EmissionsClass: Co2EmissionsEnum.optional(),
        totalWeight: z.number().optional(),
        cuisineType: z.array(CuisineTypeEnum).optional(),
        mealType: z.array(MealTypeEnum).optional(),
        dishType: z.array(DishTypeEnum).optional(),
        instructions: z.array(z.string()).optional(),
        tags: z.array(z.string()).optional(),
        externalId: z.string().optional(),
        totalNutrients: z.record(z.string(), NutrientInfoSchema).optional(),
        totalDaily: z.record(z.string(), NutrientInfoSchema).optional(),
        digest: z.array(DigestEntrySchema).optional(),
    });
    
    const LinkNextSectionSchema = z.object({ title: z.string().optional(), href: z.url() });
    const LinkSelectionSchema = z.object({ self: LinkNextSectionSchema });

    const RecipeLeafSchema = z.object({
        assigned: z.union([z.url(), RecipeSchema]),
        _links: LinkSelectionSchema.optional(),
    });
    
    type MealBranch = { sections?: Record<string, z.infer<typeof RecipeLeafSchema> | MealBranch>; };

    const MealBranchSchema: z.ZodType<MealBranch> = z.lazy(() => z.object({
        sections: z.record(z.enum(getEnumValues(enums.MealSection)), z.union([RecipeLeafSchema, MealBranchSchema])).optional(),
    }));

    const MealPlanResponseSchema = z.object({
        status: z.enum(getEnumValues(enums.ResponseStatus)).optional(),
        _links: z.object({ next: LinkNextSectionSchema }).optional(),
        selection: z.array(MealBranchSchema).optional(),
    });

    return {
        RecipeSchema,
        MealPlanResponseSchema,
        IngredientSchema,
    };
}