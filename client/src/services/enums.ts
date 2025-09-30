import apiClient from "./apiClient";
import { AllEnums, EnumsFromServer } from "../schemas/enumsSchemas";

let cachedAlready : boolean = false;
let cachedEnums: AllEnums | null = null;
async function callAllEnums(): Promise<AllEnums | null> {
    if (cachedEnums) {
        return cachedEnums; // Return cached value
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
    //If no enums
    if (!enums) return null;
    //If is already cached
    if (cachedAlready) {
        return enums; // Already processed
    }
    //If is the first time processing
    Object.entries(enums).filter(([key, _]) => key !== 'UserActivity').forEach(([_, record]) => {
        Object.entries(record).forEach(([enumKey, enumValue]) => {
            record[enumKey] = toTitleCase(enumValue);
        });
    });
    cachedAlready = true;
    return enums;
}