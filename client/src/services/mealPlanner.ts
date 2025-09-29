import apiClient from "./apiClient";

export const generateMealPlan = async (preferences: any) => {
  const response = await apiClient.post("/meal-plan/generate", preferences);
  return response.data;
};
