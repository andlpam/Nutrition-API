
class NutritionPlan {
  final int id;
  final int userId;
  final DateTime startUsingDate;
  final DateTime? endUsingDate;
  final String trainingType;
  final double? targetCalories;
  final double? targetProteinG;
  final double? targetCarbsG;
  final double? targetFatG;
  final bool isActive;
  final DateTime createdAt;
  final List<DailyPlan> dailyPlans;

  NutritionPlan({
    required this.id,
    required this.userId,
    required this.startUsingDate,
    this.endUsingDate,
    required this.trainingType,
    this.targetCalories,
    this.targetProteinG,
    this.targetCarbsG,
    this.targetFatG,
    required this.isActive,
    required this.createdAt,
    this.dailyPlans = const [],
  });

  factory NutritionPlan.fromJson(Map<String, dynamic> json) {
    return NutritionPlan(
      id: json['id'],
      userId: json['user_id'],
      startUsingDate: DateTime.parse(json['start_using_date']),
      endUsingDate: json['end_using_date'] != null 
          ? DateTime.parse(json['end_using_date']) 
          : null,
      trainingType: json['training_type'],
      targetCalories: json['target_calories']?.toDouble(),
      targetProteinG: json['target_protein_g']?.toDouble(),
      targetCarbsG: json['target_carbs_g']?.toDouble(),
      targetFatG: json['target_fat_g']?.toDouble(),
      isActive: json['is_active'],
      createdAt: DateTime.parse(json['created_at']),
      dailyPlans: (json['daily_plans'] as List<dynamic>?)
          ?.map((e) => DailyPlan.fromJson(e))
          .toList() ?? [],
    );
  }
}

class DailyPlan {
  final int id;
  final int? nutritionPlanId;
  final DateTime planDate;
  final String? notes;
  final List<MealPlan> meals;

  DailyPlan({
    required this.id,
    this.nutritionPlanId,
    required this.planDate,
    this.notes,
    this.meals = const [],
  });

  factory DailyPlan.fromJson(Map<String, dynamic> json) {
    return DailyPlan(
      id: json['id'],
      nutritionPlanId: json['nutrition_plan_id'],
      planDate: DateTime.parse(json['plan_date']),
      notes: json['notes'],
      meals: (json['meals'] as List<dynamic>?)
          ?.map((e) => MealPlan.fromJson(e))
          .toList() ?? [],
    );
  }
}

class MealPlan {
  final int id;
  final int mealId;
  final int? foodId;
  final int? recipeId;
  final double? quantityConsumedG;
  final double? loggedCalories;
  final double? loggedProteinG;
  final double? loggedCarbsG;
  final double? loggedFatG;
  final String? mealName;
  final String? foodName;

  MealPlan({
    required this.id,
    required this.mealId,
    this.foodId,
    this.recipeId,
    this.quantityConsumedG,
    this.loggedCalories,
    this.loggedProteinG,
    this.loggedCarbsG,
    this.loggedFatG,
    this.mealName,
    this.foodName,
  });

  factory MealPlan.fromJson(Map<String, dynamic> json) {
    return MealPlan(
      id: json['id'],
      mealId: json['meal_id'],
      foodId: json['food_id'],
      recipeId: json['recipe_id'],
      quantityConsumedG: json['quantity_consumed_g']?.toDouble(),
      loggedCalories: json['logged_calories']?.toDouble(),
      loggedProteinG: json['logged_protein_g']?.toDouble(),
      loggedCarbsG: json['logged_carbs_g']?.toDouble(),
      loggedFatG: json['logged_fat_g']?.toDouble(),
      mealName: json['meal_name'],
      foodName: json['food_name'],
    );
  }
}
