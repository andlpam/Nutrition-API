
import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/user.dart';
import '../models/nutrition_plan.dart';

class ApiService {
  static const String baseUrl = 'http://0.0.0.0:5000'; // Your backend URL
  
  String? _token;
  
  void setToken(String token) {
    _token = token;
  }
  
  Map<String, String> get _headers {
    final headers = {
      'Content-Type': 'application/json',
    };
    if (_token != null) {
      headers['Authorization'] = 'Bearer $_token';
    }
    return headers;
  }

  // Auth endpoints
  Future<Map<String, dynamic>> login(String email, String password) async {
    final response = await http.post(
      Uri.parse('$baseUrl/auth/login'),
      headers: _headers,
      body: jsonEncode({
        'email': email,
        'password': password,
      }),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Login failed: ${response.body}');
    }
  }

  Future<Map<String, dynamic>> register(Map<String, dynamic> userData) async {
    final response = await http.post(
      Uri.parse('$baseUrl/auth/register'),
      headers: _headers,
      body: jsonEncode(userData),
    );

    if (response.statusCode == 201) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Registration failed: ${response.body}');
    }
  }

  // User endpoints
  Future<User> getUserProfile() async {
    final response = await http.get(
      Uri.parse('$baseUrl/users/me'),
      headers: _headers,
    );

    if (response.statusCode == 200) {
      return User.fromJson(jsonDecode(response.body));
    } else {
      throw Exception('Failed to get user profile: ${response.body}');
    }
  }

  Future<User> updateUserProfile(Map<String, dynamic> userData) async {
    final response = await http.put(
      Uri.parse('$baseUrl/users/me'),
      headers: _headers,
      body: jsonEncode(userData),
    );

    if (response.statusCode == 200) {
      return User.fromJson(jsonDecode(response.body));
    } else {
      throw Exception('Failed to update profile: ${response.body}');
    }
  }

  // Nutrition Plan endpoints
  Future<List<NutritionPlan>> getNutritionPlans() async {
    final response = await http.get(
      Uri.parse('$baseUrl/nutrition-plans'),
      headers: _headers,
    );

    if (response.statusCode == 200) {
      final List<dynamic> data = jsonDecode(response.body);
      return data.map((e) => NutritionPlan.fromJson(e)).toList();
    } else {
      throw Exception('Failed to get nutrition plans: ${response.body}');
    }
  }

  Future<NutritionPlan> createNutritionPlan(Map<String, dynamic> planData) async {
    final response = await http.post(
      Uri.parse('$baseUrl/nutrition-plans'),
      headers: _headers,
      body: jsonEncode(planData),
    );

    if (response.statusCode == 201) {
      return NutritionPlan.fromJson(jsonDecode(response.body));
    } else {
      throw Exception('Failed to create nutrition plan: ${response.body}');
    }
  }

  Future<Map<String, dynamic>> generateMealPlan(int userId) async {
    final response = await http.post(
      Uri.parse('$baseUrl/nutrition-plans/generate/$userId'),
      headers: _headers,
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to generate meal plan: ${response.body}');
    }
  }

  Future<NutritionPlan> getNutritionPlan(int planId) async {
    final response = await http.get(
      Uri.parse('$baseUrl/nutrition-plans/$planId'),
      headers: _headers,
    );

    if (response.statusCode == 200) {
      return NutritionPlan.fromJson(jsonDecode(response.body));
    } else {
      throw Exception('Failed to get nutrition plan: ${response.body}');
    }
  }
}
