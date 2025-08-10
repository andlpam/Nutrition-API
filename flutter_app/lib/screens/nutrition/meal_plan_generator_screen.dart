
import 'package:flutter/material.dart';
import 'package:flutter/cupertino.dart';
import 'package:provider/provider.dart';
import '../../providers/auth_provider.dart';
import '../../providers/nutrition_provider.dart';

class MealPlanGeneratorScreen extends StatefulWidget {
  const MealPlanGeneratorScreen({super.key});

  @override
  State<MealPlanGeneratorScreen> createState() => _MealPlanGeneratorScreenState();
}

class _MealPlanGeneratorScreenState extends State<MealPlanGeneratorScreen> {
  bool _isGenerating = false;

  Future<void> _generateMealPlan() async {
    final authProvider = Provider.of<AuthProvider>(context, listen: false);
    final nutritionProvider = Provider.of<NutritionProvider>(context, listen: false);

    if (authProvider.currentUser == null) return;

    setState(() {
      _isGenerating = true;
    });

    final result = await nutritionProvider.generateMealPlan(authProvider.currentUser!.id);

    setState(() {
      _isGenerating = false;
    });

    if (mounted) {
      if (result != null) {
        _showSuccessDialog(result);
      } else {
        _showErrorDialog(nutritionProvider.errorMessage ?? 'Failed to generate meal plan');
      }
    }
  }

  void _showSuccessDialog(Map<String, dynamic> result) {
    showCupertinoDialog(
      context: context,
      builder: (context) => CupertinoAlertDialog(
        title: const Text('Meal Plan Generated!'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Text('Your personalized 7-day meal plan has been created successfully.'),
            const SizedBox(height: 16),
            if (result['user_profile'] != null) ...[
              Text(
                'Daily Calories: ${result['user_profile']['daily_calories']?.toInt() ?? 'N/A'} kcal',
                style: const TextStyle(fontWeight: FontWeight.w600),
              ),
              const SizedBox(height: 8),
              Text(
                'Training Focus: ${result['user_profile']['training_type'] ?? 'N/A'}',
                style: const TextStyle(fontWeight: FontWeight.w600),
              ),
            ],
          ],
        ),
        actions: [
          CupertinoDialogAction(
            child: const Text('View Plans'),
            onPressed: () {
              Navigator.pop(context);
              Navigator.pop(context);
              // Navigate to nutrition plans
            },
          ),
          CupertinoDialogAction(
            isDefaultAction: true,
            child: const Text('OK'),
            onPressed: () => Navigator.pop(context),
          ),
        ],
      ),
    );
  }

  void _showErrorDialog(String message) {
    showCupertinoDialog(
      context: context,
      builder: (context) => CupertinoAlertDialog(
        title: const Text('Generation Failed'),
        content: Text(message),
        actions: [
          CupertinoDialogAction(
            child: const Text('OK'),
            onPressed: () => Navigator.pop(context),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Generate Meal Plan'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back_ios),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      body: Consumer2<AuthProvider, NutritionProvider>(
        builder: (context, authProvider, nutritionProvider, child) {
          return SingleChildScrollView(
            padding: const EdgeInsets.all(24.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // Header
                const Text(
                  'AI-Powered Meal Planning',
                  style: TextStyle(
                    fontSize: 28,
                    fontWeight: FontWeight.bold,
                  ),
                  textAlign: TextAlign.center,
                ),
                const SizedBox(height: 8),
                Text(
                  'Create a personalized 7-day nutrition plan based on your profile and training goals',
                  style: TextStyle(
                    fontSize: 16,
                    color: Theme.of(context).textTheme.bodyMedium?.color?.withOpacity(0.7),
                  ),
                  textAlign: TextAlign.center,
                ),
                
                const SizedBox(height: 40),
                
                // User Info Card
                if (authProvider.currentUser != null) ...[
                  Card(
                    child: Padding(
                      padding: const EdgeInsets.all(16.0),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Text(
                            'Your Profile',
                            style: TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          const SizedBox(height: 16),
                          
                          _buildProfileRow('Name', authProvider.currentUser!.fullName),
                          _buildProfileRow('Training Type', authProvider.currentUser!.trainingType),
                          
                          if (authProvider.currentUser!.age != null)
                            _buildProfileRow('Age', '${authProvider.currentUser!.age} years'),
                          
                          if (authProvider.currentUser!.weightKg != null)
                            _buildProfileRow('Weight', '${authProvider.currentUser!.weightKg} kg'),
                          
                          if (authProvider.currentUser!.heightCm != null)
                            _buildProfileRow('Height', '${authProvider.currentUser!.heightCm} cm'),
                          
                          if (authProvider.currentUser!.allergies != null && 
                              authProvider.currentUser!.allergies!.isNotEmpty)
                            _buildProfileRow('Allergies', authProvider.currentUser!.allergies!),
                        ],
                      ),
                    ),
                  ),
                  
                  const SizedBox(height: 32),
                ],
                
                // Features List
                Card(
                  child: Padding(
                    padding: const EdgeInsets.all(16.0),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text(
                          'What You\'ll Get',
                          style: TextStyle(
                            fontSize: 18,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                        const SizedBox(height: 16),
                        
                        _buildFeatureItem('📅', '7-day personalized meal plan'),
                        _buildFeatureItem('🎯', 'Optimized for your training goals'),
                        _buildFeatureItem('🍎', 'Balanced macro and micronutrients'),
                        _buildFeatureItem('⚡', 'Energy-optimized meal timing'),
                        _buildFeatureItem('💧', 'Hydration and electrolyte guidance'),
                        _buildFeatureItem('🚫', 'Respects your dietary restrictions'),
                      ],
                    ),
                  ),
                ),
                
                const SizedBox(height: 40),
                
                // Generate Button
                SizedBox(
                  height: 56,
                  child: ElevatedButton(
                    onPressed: (_isGenerating || nutritionProvider.isLoading) 
                        ? null 
                        : _generateMealPlan,
                    child: _isGenerating || nutritionProvider.isLoading
                        ? const Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              CupertinoActivityIndicator(color: Colors.white),
                              SizedBox(width: 12),
                              Text('Generating...'),
                            ],
                          )
                        : const Text(
                            'Generate My Meal Plan',
                            style: TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w600,
                            ),
                          ),
                  ),
                ),
                
                const SizedBox(height: 16),
                
                // Disclaimer
                Text(
                  'This meal plan is generated based on your profile and general nutrition guidelines. Please consult with a healthcare professional for personalized dietary advice.',
                  style: TextStyle(
                    fontSize: 12,
                    color: Theme.of(context).textTheme.bodyMedium?.color?.withOpacity(0.6),
                  ),
                  textAlign: TextAlign.center,
                ),
              ],
            ),
          );
        },
      ),
    );
  }

  Widget _buildProfileRow(String label, String value) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 8.0),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Text(
            label,
            style: const TextStyle(fontWeight: FontWeight.w500),
          ),
          Flexible(
            child: Text(
              value,
              style: TextStyle(
                color: Theme.of(context).textTheme.bodyMedium?.color?.withOpacity(0.8),
              ),
              textAlign: TextAlign.end,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildFeatureItem(String emoji, String text) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 12.0),
      child: Row(
        children: [
          Text(emoji, style: const TextStyle(fontSize: 20)),
          const SizedBox(width: 12),
          Expanded(
            child: Text(
              text,
              style: const TextStyle(fontSize: 16),
            ),
          ),
        ],
      ),
    );
  }
}
