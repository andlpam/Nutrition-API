import {z} from 'zod';

export const sTosRecordSchema = z.record(z.string(), z.string());
export const sToiRecordSchema = z.record(z.string(), z.number().int());
export const sTonRecordSchema = z.record(z.string(),z.number());