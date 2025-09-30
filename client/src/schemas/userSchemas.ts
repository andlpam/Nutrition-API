import { z } from 'zod';


export const UserParametersInputSchema = z.object({
    age: z.number().positive().min(16),
    weightKg: z.number().positive(),
    heightCm: z.number().positive(),
    sex: z.string(), // In a real app, you'd use a dynamic enum here too!
    activityLevel: z.number(), // Same here
    objective: z.string(), // Same here
    dietaryApproach: z.array(z.string()).optional(),
    allergies: z.array(z.string()).optional(),
    intolerances: z.array(z.string()).optional(),
    dislikes: z.array(z.string()).optional(),
});

export type UserParametersInput = z.infer<typeof UserParametersInputSchema>;
