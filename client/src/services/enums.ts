import apiClient from "./apiClient";
import { AllEnums, EnumsFromServer } from "../schemas/enumsSchemas";

let cachedEnums: AllEnums | null = null;
async function callAllEnums(): Promise<AllEnums | null> {
    if (cachedEnums) {
        return cachedEnums;
    }
    const response = await apiClient.get("/api/v1/enums/get");
    try {
        const parsed = EnumsFromServer.parse(response.data);
        cachedEnums = parsed;
        return parsed;
    } catch (error) {
        console.error("Failed to parse enums from server:", error);
        return null;
    }
}

function toTitleCase(str:string) {
  return str.toLowerCase().split(' ').map(function(word) {
    return word.charAt(0).toUpperCase() + word.slice(1);
  }).join(' ');
}
//Put all the enums in Title case
export async function getAllEnums(): Promise<AllEnums | null> {
    const enums = await callAllEnums();
    if (!enums) return null;

    Object.entries(enums).filter(([key, _]) => key !== 'UserActivity').forEach(([_, record]) => {
        Object.entries(record).forEach(([enumKey, enumValue]) => {
            record[enumKey] = toTitleCase(enumValue);
        });
    });
    return enums;
}