import { useState } from "react";
import { Calendar, Target, Zap, Clock, Plus, RefreshCw } from "lucide-react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { Progress } from "./ui/progress";
import { MealCard } from "./MealCard";

interface DashboardProps {
  userPreferences: any;
  onGenerateNewPlan: () => void;
}

export function Dashboard({ userPreferences, onGenerateNewPlan }: DashboardProps) {
  const [currentDate] = useState(new Date());
  
  // Mock data for today's meals
  const todaysMeals = [
    {
      id: "1",
      name: "Berry Smoothie Bowl",
      image: "https://images.unsplash.com/photo-1610450622351-340b283813b9?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxicmVha2Zhc3QlMjBzbW9vdGhpZSUyMGJvd2x8ZW58MXx8fHwxNzU4MzcwNzQyfDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
      prepTime: 10,
      servings: 1,
      calories: 320,
      tags: ["Vegan", "High Protein", "Quick"],
      description: "Nutritious smoothie bowl topped with fresh berries and granola",
      mealType: "breakfast" as const
    },
    {
      id: "2",
      name: "Mediterranean Quinoa Bowl",
      image: "https://images.unsplash.com/photo-1570649858175-c069f54aa13b?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxoZWFsdGh5JTIwbWVhbCUyMHByZXAlMjBib3dsc3xlbnwxfHx8fDE3NTgzNzA3NDB8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
      prepTime: 20,
      servings: 2,
      calories: 450,
      tags: ["Vegetarian", "Mediterranean", "High Fiber"],
      description: "Fresh quinoa bowl with chickpeas, cucumber, and tahini dressing",
      mealType: "lunch" as const
    },
    {
      id: "3",
      name: "Grilled Salmon with Vegetables",
      image: "https://images.unsplash.com/photo-1708388464725-5c62c6e4574d?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxncmlsbGVkJTIwc2FsbW9uJTIwZGlubmVyfGVufDF8fHx8MTc1ODMxMzkwOHww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
      prepTime: 25,
      servings: 2,
      calories: 520,
      tags: ["High Protein", "Omega-3", "Low Carb"],
      description: "Perfectly grilled salmon with roasted seasonal vegetables",
      mealType: "dinner" as const
    }
  ];

  const dailyNutrition = {
    calories: { current: 1290, target: 1800 },
    protein: { current: 85, target: 120 },
    carbs: { current: 120, target: 180 },
    fat: { current: 45, target: 60 }
  };

  const weekDays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  const currentDayIndex = (currentDate.getDay() + 6) % 7; // Monday = 0

  return (
    <div className="min-h-screen bg-gray-50 pb-20">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="p-4">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">
                Good morning! 👋
              </h1>
              <p className="text-gray-600">
                {currentDate.toLocaleDateString('en-US', { 
                  weekday: 'long', 
                  month: 'long', 
                  day: 'numeric' 
                })}
              </p>
            </div>
            <Button
              variant="outline"
              size="sm"
              onClick={onGenerateNewPlan}
              className="flex items-center gap-2"
            >
              <RefreshCw size={16} />
              New Plan
            </Button>
          </div>

          {/* Week Navigator */}
          <div className="flex justify-between items-center bg-gray-50 rounded-lg p-2">
            {weekDays.map((day, index) => (
              <div
                key={day}
                className={`flex flex-col items-center p-2 rounded-md transition-all duration-200 ${
                  index === currentDayIndex 
                    ? 'bg-blue-500 text-white' 
                    : 'text-gray-600'
                }`}
              >
                <span className="text-xs font-medium">{day}</span>
                <span className="text-lg font-semibold mt-1">
                  {new Date(currentDate.getTime() + (index - currentDayIndex) * 24 * 60 * 60 * 1000).getDate()}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div className="p-4 space-y-6">
        {/* Daily Goals */}
        <Card className="p-4">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-semibold flex items-center gap-2">
              <Target size={20} className="text-blue-500" />
              Today's Goals
            </h2>
            <Badge variant="secondary" className="bg-green-100 text-green-800">
              On Track
            </Badge>
          </div>
          
          <div className="grid grid-cols-2 gap-4">
            {Object.entries(dailyNutrition).map(([key, value]) => (
              <div key={key} className="space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="capitalize font-medium">{key}</span>
                  <span className="text-gray-600">
                    {value.current}/{value.target}
                    {key === 'calories' ? ' cal' : 'g'}
                  </span>
                </div>
                <Progress 
                  value={(value.current / value.target) * 100} 
                  className="h-2"
                />
              </div>
            ))}
          </div>
        </Card>

        {/* Quick Stats */}
        <div className="grid grid-cols-3 gap-3">
          <Card className="p-3 text-center">
            <Zap className="text-orange-500 mx-auto mb-2" size={24} />
            <p className="text-2xl font-bold text-gray-900">7</p>
            <p className="text-xs text-gray-600">Day Streak</p>
          </Card>
          <Card className="p-3 text-center">
            <Clock className="text-blue-500 mx-auto mb-2" size={24} />
            <p className="text-2xl font-bold text-gray-900">18</p>
            <p className="text-xs text-gray-600">Avg Cook Time</p>
          </Card>
          <Card className="p-3 text-center">
            <Calendar className="text-green-500 mx-auto mb-2" size={24} />
            <p className="text-2xl font-bold text-gray-900">28</p>
            <p className="text-xs text-gray-600">Meals Planned</p>
          </Card>
        </div>

        {/* Today's Meals */}
        <div>
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-semibold">Today's Meals</h2>
            <Button variant="ghost" size="sm" className="text-blue-500">
              View All
            </Button>
          </div>
          
          <div className="space-y-4">
            {todaysMeals.map((meal) => (
              <MealCard key={meal.id} {...meal} />
            ))}
          </div>
        </div>

        {/* Quick Actions */}
        <Card className="p-4">
          <h3 className="font-semibold mb-3">Quick Actions</h3>
          <div className="grid grid-cols-2 gap-3">
            <Button variant="outline" className="justify-start">
              <Plus size={16} className="mr-2" />
              Add Snack
            </Button>
            <Button variant="outline" className="justify-start">
              <Calendar size={16} className="mr-2" />
              Plan Week
            </Button>
          </div>
        </Card>
      </div>
    </div>
  );
}