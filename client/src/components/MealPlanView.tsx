import { useState } from "react";
import { ChevronLeft, ChevronRight, Calendar, Download, Share } from "lucide-react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { MealCard } from "./MealCard";

export function MealPlanView() {
  const [currentWeek, setCurrentWeek] = useState(0);
  
  // Mock meal plan data for the week
  const weekMeals = {
    Monday: [
      {
        id: "1",
        name: "Berry Smoothie Bowl",
        image: "https://images.unsplash.com/photo-1610450622351-340b283813b9?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxicmVha2Zhc3QlMjBzbW9vdGhpZSUyMGJvd2x8ZW58MXx8fHwxNzU4MzcwNzQyfDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
        prepTime: 10,
        servings: 1,
        calories: 320,
        tags: ["Vegan", "High Protein"],
        description: "Nutritious smoothie bowl with fresh berries",
        mealType: "breakfast" as const
      },
      {
        id: "2",
        name: "Quinoa Salad",
        image: "https://images.unsplash.com/photo-1570649858175-c069f54aa13b?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxoZWFsdGh5JTIwbWVhbCUyMHByZXAlMjBib3dsc3xlbnwxfHx8fDE3NTgzNzA3NDB8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
        prepTime: 20,
        servings: 2,
        calories: 450,
        tags: ["Vegetarian", "High Fiber"],
        description: "Fresh quinoa salad with vegetables",
        mealType: "lunch" as const
      },
      {
        id: "3",
        name: "Grilled Salmon",
        image: "https://images.unsplash.com/photo-1708388464725-5c62c6e4574d?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxncmlsbGVkJTIwc2FsbW9uJTIwZGlubmVyfGVufDF8fHx8MTc1ODMxMzkwOHww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral",
        prepTime: 25,
        servings: 2,
        calories: 520,
        tags: ["High Protein", "Omega-3"],
        description: "Grilled salmon with vegetables",
        mealType: "dinner" as const
      }
    ]
  };

  const days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
  const currentDate = new Date();
  
  const getWeekDates = (weekOffset: number) => {
    const start = new Date(currentDate);
    start.setDate(currentDate.getDate() - currentDate.getDay() + 1 + (weekOffset * 7));
    return days.map((_, index) => {
      const date = new Date(start);
      date.setDate(start.getDate() + index);
      return date;
    });
  };

  const weekDates = getWeekDates(currentWeek);

  return (
    <div className="min-h-screen bg-gray-50 pb-20">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="p-4">
          <div className="flex items-center justify-between mb-4">
            <h1 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
              <Calendar size={24} />
              Meal Plan
            </h1>
            <div className="flex gap-2">
              <Button variant="outline" size="sm">
                <Share size={16} className="mr-1" />
                Share
              </Button>
              <Button variant="outline" size="sm">
                <Download size={16} className="mr-1" />
                Export
              </Button>
            </div>
          </div>

          {/* Week Navigator */}
          <div className="flex items-center justify-between mb-4">
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setCurrentWeek(currentWeek - 1)}
            >
              <ChevronLeft size={16} />
            </Button>
            
            <div className="text-center">
              <h2 className="font-semibold">
                {weekDates[0].toLocaleDateString('en-US', { month: 'long', day: 'numeric' })} - {' '}
                {weekDates[6].toLocaleDateString('en-US', { month: 'long', day: 'numeric' })}
              </h2>
              <p className="text-sm text-gray-500">
                {currentWeek === 0 ? 'This Week' : 
                 currentWeek === 1 ? 'Next Week' : 
                 currentWeek === -1 ? 'Last Week' : 
                 `${Math.abs(currentWeek)} weeks ${currentWeek > 0 ? 'ahead' : 'ago'}`}
              </p>
            </div>

            <Button
              variant="ghost"
              size="sm"
              onClick={() => setCurrentWeek(currentWeek + 1)}
            >
              <ChevronRight size={16} />
            </Button>
          </div>

          {/* Quick stats for the week */}
          <div className="grid grid-cols-3 gap-4">
            <div className="text-center">
              <p className="text-2xl font-bold text-green-600">21</p>
              <p className="text-xs text-gray-600">Meals Planned</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-blue-600">4.2h</p>
              <p className="text-xs text-gray-600">Total Cook Time</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-purple-600">$127</p>
              <p className="text-xs text-gray-600">Est. Cost</p>
            </div>
          </div>
        </div>
      </div>

      <div className="p-4">
        {/* Daily meal plans */}
        <div className="space-y-4">
          {days.map((day, index) => {
            const dayMeals = weekMeals.Monday || []; // Using Monday data for all days for demo
            const date = weekDates[index];
            const isToday = date.toDateString() === new Date().toDateString();
            
            return (
              <Card key={day} className={`p-4 ${isToday ? 'ring-2 ring-blue-500 bg-blue-50' : ''}`}>
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center gap-3">
                    <div>
                      <h3 className="font-semibold text-gray-900">{day}</h3>
                      <p className="text-sm text-gray-500">
                        {date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                      </p>
                    </div>
                    {isToday && (
                      <Badge className="bg-blue-500">Today</Badge>
                    )}
                  </div>
                  
                  <div className="text-right">
                    <p className="text-sm font-medium">
                      {dayMeals.reduce((total, meal) => total + meal.calories, 0)} cal
                    </p>
                    <p className="text-xs text-gray-500">
                      {dayMeals.length} meals
                    </p>
                  </div>
                </div>

                {dayMeals.length > 0 ? (
                  <div className="grid gap-3">
                    {dayMeals.map((meal) => (
                      <div key={meal.id} className="bg-white rounded-lg p-3 border border-gray-100">
                        <div className="flex items-center gap-3">
                          <img
                            src={meal.image}
                            alt={meal.name}
                            className="w-16 h-16 rounded-lg object-cover"
                          />
                          <div className="flex-1">
                            <div className="flex items-center gap-2 mb-1">
                              <Badge 
                                className={`text-xs ${
                                  meal.mealType === 'breakfast' ? 'bg-orange-100 text-orange-800' :
                                  meal.mealType === 'lunch' ? 'bg-green-100 text-green-800' :
                                  meal.mealType === 'dinner' ? 'bg-blue-100 text-blue-800' :
                                  'bg-purple-100 text-purple-800'
                                } border-0`}
                              >
                                {meal.mealType}
                              </Badge>
                            </div>
                            <h4 className="font-medium text-gray-900">{meal.name}</h4>
                            <p className="text-sm text-gray-500">
                              {meal.prepTime} min • {meal.calories} cal
                            </p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    <Calendar size={24} className="mx-auto mb-2 opacity-50" />
                    <p className="text-sm">No meals planned for this day</p>
                    <Button variant="ghost" size="sm" className="mt-2 text-blue-500">
                      Add Meals
                    </Button>
                  </div>
                )}
              </Card>
            );
          })}
        </div>

        {/* Week summary */}
        <Card className="p-4 mt-6 bg-gradient-to-r from-blue-50 to-purple-50 border-blue-200">
          <h3 className="font-semibold mb-3">Week Summary</h3>
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <p className="text-gray-600">Avg. Daily Calories</p>
              <p className="font-semibold">1,680 cal</p>
            </div>
            <div>
              <p className="text-gray-600">Avg. Cook Time</p>
              <p className="font-semibold">22 min</p>
            </div>
            <div>
              <p className="text-gray-600">Dietary Goals</p>
              <p className="font-semibold text-green-600">95% met</p>
            </div>
            <div>
              <p className="text-gray-600">Variety Score</p>
              <p className="font-semibold text-blue-600">Excellent</p>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}