import { useState } from "react";
import { Sparkles, Calendar, Clock, DollarSign, Users, ChefHat, Zap } from "lucide-react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { Slider } from "./ui/slider";
import { Label } from "./ui/label";
import { Switch } from "./ui/switch";

interface GeneratePlanProps {
  onGenerate: (options: any) => void;
}

export function GeneratePlan({ onGenerate }: GeneratePlanProps) {
  const [generating, setGenerating] = useState(false);
  const [options, setOptions] = useState({
    duration: 7, // days
    budget: "moderate",
    cookTime: 30,
    servings: 2,
    includeBreakfast: true,
    includeLunch: true,
    includeDinner: true,
    includeSnacks: false,
    varietyLevel: 3, // 1-5 scale
    mealPrepFriendly: false
  });

  const budgetOptions = [
    { value: "low", label: "Budget", icon: "💰", description: "$5-8 per serving" },
    { value: "moderate", label: "Moderate", icon: "💳", description: "$8-12 per serving" },
    { value: "high", label: "Premium", icon: "✨", description: "$12+ per serving" }
  ];

  const durationOptions = [
    { value: 3, label: "3 Days", icon: "📅" },
    { value: 7, label: "1 Week", icon: "🗓️" },
    { value: 14, label: "2 Weeks", icon: "📋" }
  ];

  const handleGenerate = async () => {
    setGenerating(true);
    
    // Simulate API call to backend
    setTimeout(() => {
      onGenerate(options);
      setGenerating(false);
    }, 3000);
  };

  const varietyLabels = ["Simple", "Basic", "Balanced", "Diverse", "Adventurous"];

  return (
    <div className="min-h-screen bg-gray-50 pb-20">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-500 to-purple-600 text-white">
        <div className="p-4">
          <div className="flex items-center gap-3 mb-2">
            <Sparkles size={28} />
            <h1 className="text-2xl font-bold">Generate Meal Plan</h1>
          </div>
          <p className="text-blue-100">
            Customize your perfect meal plan in seconds
          </p>
        </div>
      </div>

      <div className="p-4 space-y-6">
        {/* Duration Selection */}
        <Card className="p-4">
          <Label className="text-base font-semibold mb-3 block flex items-center gap-2">
            <Calendar size={18} />
            Plan Duration
          </Label>
          <div className="grid grid-cols-3 gap-3">
            {durationOptions.map((option) => (
              <button
                key={option.value}
                onClick={() => setOptions({ ...options, duration: option.value })}
                className={`p-3 rounded-lg border-2 transition-all duration-200 ${
                  options.duration === option.value
                    ? 'border-blue-500 bg-blue-50'
                    : 'border-gray-200 bg-white'
                }`}
              >
                <div className="text-2xl mb-1">{option.icon}</div>
                <div className="text-sm font-medium">{option.label}</div>
              </button>
            ))}
          </div>
        </Card>

        {/* Budget Selection */}
        <Card className="p-4">
          <Label className="text-base font-semibold mb-3 block flex items-center gap-2">
            <DollarSign size={18} />
            Budget Range
          </Label>
          <div className="space-y-3">
            {budgetOptions.map((budget) => (
              <button
                key={budget.value}
                onClick={() => setOptions({ ...options, budget: budget.value })}
                className={`w-full p-3 rounded-lg border-2 transition-all duration-200 text-left ${
                  options.budget === budget.value
                    ? 'border-blue-500 bg-blue-50'
                    : 'border-gray-200 bg-white'
                }`}
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <span className="text-2xl">{budget.icon}</span>
                    <div>
                      <div className="font-medium">{budget.label}</div>
                      <div className="text-sm text-gray-600">{budget.description}</div>
                    </div>
                  </div>
                  {options.budget === budget.value && (
                    <div className="text-blue-500">
                      <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                      </svg>
                    </div>
                  )}
                </div>
              </button>
            ))}
          </div>
        </Card>

        {/* Cooking Preferences */}
        <Card className="p-4">
          <Label className="text-base font-semibold mb-4 block flex items-center gap-2">
            <ChefHat size={18} />
            Cooking Preferences
          </Label>
          
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Max cooking time</span>
                <span className="text-sm text-gray-600">{options.cookTime} min</span>
              </div>
              <Slider
                value={[options.cookTime]}
                onValueChange={(value) => setOptions({ ...options, cookTime: value[0] })}
                max={90}
                min={10}
                step={5}
                className="w-full"
              />
              <div className="flex justify-between text-xs text-gray-500 mt-1">
                <span>10 min</span>
                <span>Quick</span>
                <span>90 min</span>
              </div>
            </div>

            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Servings per meal</span>
                <span className="text-sm text-gray-600">{options.servings}</span>
              </div>
              <Slider
                value={[options.servings]}
                onValueChange={(value) => setOptions({ ...options, servings: value[0] })}
                max={8}
                min={1}
                step={1}
                className="w-full"
              />
            </div>

            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm font-medium">Variety level</span>
                <span className="text-sm text-gray-600">{varietyLabels[options.varietyLevel - 1]}</span>
              </div>
              <Slider
                value={[options.varietyLevel]}
                onValueChange={(value) => setOptions({ ...options, varietyLevel: value[0] })}
                max={5}
                min={1}
                step={1}
                className="w-full"
              />
            </div>
          </div>
        </Card>

        {/* Meal Types */}
        <Card className="p-4">
          <Label className="text-base font-semibold mb-3 block flex items-center gap-2">
            <Clock size={18} />
            Include Meals
          </Label>
          
          <div className="space-y-3">
            {[
              { key: 'includeBreakfast', label: 'Breakfast', icon: '🌅' },
              { key: 'includeLunch', label: 'Lunch', icon: '☀️' },
              { key: 'includeDinner', label: 'Dinner', icon: '🌙' },
              { key: 'includeSnacks', label: 'Snacks', icon: '🍎' }
            ].map(({ key, label, icon }) => (
              <div key={key} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-3">
                  <span className="text-xl">{icon}</span>
                  <span className="font-medium">{label}</span>
                </div>
                <Switch
                  checked={options[key as keyof typeof options] as boolean}
                  onCheckedChange={(checked) => setOptions({ ...options, [key]: checked })}
                />
              </div>
            ))}
          </div>
        </Card>

        {/* Additional Options */}
        <Card className="p-4">
          <Label className="text-base font-semibold mb-3 block flex items-center gap-2">
            <Zap size={18} />
            Special Options
          </Label>
          
          <div className="space-y-3">
            <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
              <div className="flex items-center gap-3">
                <span className="text-xl">📦</span>
                <div>
                  <span className="font-medium block">Meal Prep Friendly</span>
                  <span className="text-sm text-gray-600">Recipes that store and reheat well</span>
                </div>
              </div>
              <Switch
                checked={options.mealPrepFriendly}
                onCheckedChange={(checked) => setOptions({ ...options, mealPrepFriendly: checked })}
              />
            </div>
          </div>
        </Card>

        {/* Generate Button */}
        <div className="pt-4">
          <Button
            onClick={handleGenerate}
            disabled={generating}
            className="w-full py-4 text-lg font-semibold bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 transition-all duration-200"
            size="lg"
          >
            {generating ? (
              <div className="flex items-center gap-2">
                <div className="animate-spin rounded-full h-5 w-5 border-2 border-white border-t-transparent"></div>
                Generating Your Perfect Plan...
              </div>
            ) : (
              <div className="flex items-center gap-2">
                <Sparkles size={20} />
                Generate Meal Plan
              </div>
            )}
          </Button>
        </div>

        {/* Preview */}
        <Card className="p-4 bg-gradient-to-r from-green-50 to-blue-50 border-green-200">
          <h3 className="font-semibold mb-2 flex items-center gap-2">
            <span>📊</span>
            Plan Preview
          </h3>
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <p className="text-gray-600">Duration</p>
              <p className="font-semibold">{options.duration} days</p>
            </div>
            <div>
              <p className="text-gray-600">Est. Meals</p>
              <p className="font-semibold">
                {options.duration * (
                  (options.includeBreakfast ? 1 : 0) +
                  (options.includeLunch ? 1 : 0) +
                  (options.includeDinner ? 1 : 0) +
                  (options.includeSnacks ? 1 : 0)
                )} total
              </p>
            </div>
            <div>
              <p className="text-gray-600">Max Cook Time</p>
              <p className="font-semibold">{options.cookTime} min</p>
            </div>
            <div>
              <p className="text-gray-600">Budget</p>
              <p className="font-semibold capitalize">{options.budget}</p>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}