
class User {
  final int id;
  final String fullName;
  final String email;
  final int? age;
  final String? sex;
  final String? ethnicity;
  final double? heightCm;
  final double? weightKg;
  final String trainingType;
  final String? dietaryPreferences;
  final String? allergies;
  final String? intolerances;
  final bool isActive;
  final DateTime createdAt;

  User({
    required this.id,
    required this.fullName,
    required this.email,
    this.age,
    this.sex,
    this.ethnicity,
    this.heightCm,
    this.weightKg,
    required this.trainingType,
    this.dietaryPreferences,
    this.allergies,
    this.intolerances,
    required this.isActive,
    required this.createdAt,
  });

  factory User.fromJson(Map<String, dynamic> json) {
    return User(
      id: json['id'],
      fullName: json['full_name'],
      email: json['email'],
      age: json['age'],
      sex: json['sex'],
      ethnicity: json['ethnicity'],
      heightCm: json['height_cm']?.toDouble(),
      weightKg: json['weight_kg']?.toDouble(),
      trainingType: json['training_type'],
      dietaryPreferences: json['dietary_preferences'],
      allergies: json['allergies'],
      intolerances: json['intolerances'],
      isActive: json['is_active'],
      createdAt: DateTime.parse(json['created_at']),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'full_name': fullName,
      'email': email,
      'age': age,
      'sex': sex,
      'ethnicity': ethnicity,
      'height_cm': heightCm,
      'weight_kg': weightKg,
      'training_type': trainingType,
      'dietary_preferences': dietaryPreferences,
      'allergies': allergies,
      'intolerances': intolerances,
      'is_active': isActive,
      'created_at': createdAt.toIso8601String(),
    };
  }
}
