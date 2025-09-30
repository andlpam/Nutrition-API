import {z} from 'zod';
import { sToiRecordSchema } from "./commonSchemas";
import { sTosRecordSchema } from "./commonSchemas";


export const EnumsFromServer =  z.object({
    UserSex : sTosRecordSchema,
    UserEthnicity : sTosRecordSchema,
    UserActivity : sToiRecordSchema,
    Allergens : sTosRecordSchema,
    TrainingTypes : sTosRecordSchema,
    UserObjective : sTosRecordSchema,
    CautionLabel : sTosRecordSchema,
    DietaryApproach : sTosRecordSchema,
    CuisineType : sTosRecordSchema,
    DishType : sTosRecordSchema,
    MealSection : sTosRecordSchema,
    MealType : sTosRecordSchema,
    ImagesSizes : sTosRecordSchema,
    ImagesMeasurements : sToiRecordSchema,
    NutrientTag : sTosRecordSchema,
    ResponseStatus : sTosRecordSchema,
    Co2Emissions : sTosRecordSchema,
    LabelsForPreferencesOrDislikes : sTosRecordSchema,
    LabelsForAllergens : sTosRecordSchema,
    LabelsForIntolerances : sTosRecordSchema,
    DietLabel : sTosRecordSchema,
    FoodType: sTosRecordSchema,
})

export type AllEnums = z.infer<typeof EnumsFromServer>;