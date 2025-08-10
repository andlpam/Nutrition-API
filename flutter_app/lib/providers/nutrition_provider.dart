
import 'package:flutter/foundation.dart';
import '../services/api_service.dart';
import '../models/nutrition_plan.dart';

class NutritionProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();
  
  List<NutritionPlan> _nutritionPlans = [];
  NutritionPlan? _currentPlan;
  bool _isLoading = false;
  String? _errorMessage;

  List<NutritionPlan> get nutritionPlans => _nutritionPlans;
  NutritionPlan? get currentPlan => _currentPlan;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  Future<void> loadNutritionPlans() async {
    try {
      _isLoading = true;
      _errorMessage = null;
      notifyListeners();

      _nutritionPlans = await _apiService.getNutritionPlans();
      
      if (_nutritionPlans.isNotEmpty) {
        _currentPlan = _nutritionPlans.firstWhere(
          (plan) => plan.isActive,
          orElse: () => _nutritionPlans.first,
        );
      }
      
      _isLoading = false;
      notifyListeners();
      
    } catch (e) {
      _errorMessage = e.toString().replaceFirst('Exception: ', '');
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> createNutritionPlan(Map<String, dynamic> planData) async {
    try {
      _isLoading = true;
      _errorMessage = null;
      notifyListeners();

      final newPlan = await _apiService.createNutritionPlan(planData);
      _nutritionPlans.add(newPlan);
      _currentPlan = newPlan;
      
      _isLoading = false;
      notifyListeners();
      return true;
      
    } catch (e) {
      _errorMessage = e.toString().replaceFirst('Exception: ', '');
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  Future<Map<String, dynamic>?> generateMealPlan(int userId) async {
    try {
      _isLoading = true;
      _errorMessage = null;
      notifyListeners();

      final result = await _apiService.generateMealPlan(userId);
      
      _isLoading = false;
      notifyListeners();
      return result;
      
    } catch (e) {
      _errorMessage = e.toString().replaceFirst('Exception: ', '');
      _isLoading = false;
      notifyListeners();
      return null;
    }
  }

  void setCurrentPlan(NutritionPlan plan) {
    _currentPlan = plan;
    notifyListeners();
  }

  void clearError() {
    _errorMessage = null;
    notifyListeners();
  }
}
