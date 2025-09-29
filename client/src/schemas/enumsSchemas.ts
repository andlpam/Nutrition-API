import {z} from 'zod';
import { sToiRecordSchema } from "./commonSchemas";
import { sTosRecordSchema } from "./commonSchemas";


export const EnumsFromServer =  z.object({
    UserSex : sTosRecordSchema,
    UserEthnicity : sTosRecordSchema,
    Allergens : sTosRecordSchema,
    TrainingTypes : sTosRecordSchema,
    UserObjective : sTosRecordSchema,
    CautionLabel : sTosRecordSchema,
    DietaryApproach : sTosRecordSchema,

    UserActivity : sToiRecordSchema,
})

export type AllEnums = z.infer<typeof EnumsFromServer>;