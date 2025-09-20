import { useState } from "react";
import { User, Settings, Heart, Target, Clock, DollarSign, Bell, HelpCircle, LogOut, Edit } from "lucide-react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { Switch } from "./ui/switch";
import { Avatar, AvatarFallback } from "./ui/avatar";

interface UserProfileProps {
  userPreferences: any;
  onEditPreferences: () => void;
}

export function UserProfile({ userPreferences, onEditPreferences }: UserProfileProps) {
  const [notifications, setNotifications] = useState({
    mealReminders: true,
    shoppingLists: true,
    nutritionTips: false,
    weeklyPlans: true
  });

  const stats = [
    { label: "Meal Plans Created", value: "12", icon: Target, color: "text-blue-500" },
    { label: "Favorite Recipes", value: "28", icon: Heart, color: "text-red-500" },
    { label: "Avg. Cook Time", value: "22 min", icon: Clock, color: "text-green-500" },
    { label: "Money Saved", value: "$340", icon: DollarSign, color: "text-purple-500" }
  ];

  const achievements = [
    { name: "Early Adopter", description: "Created your first meal plan", emoji: "🏆" },
    { name: "Consistent Planner", description: "7 days in a row", emoji: "📅" },
    { name: "Budget Master", description: "Stayed under budget for 2 weeks", emoji: "💰" },
    { name: "Variety Seeker", description: "Tried 20 different cuisines", emoji: "🌍" }
  ];

  return (
    <div className="min-h-screen bg-gray-50 pb-20">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-500 to-purple-600 text-white">
        <div className="p-4">
          <div className="flex items-center gap-4">
            <Avatar className="w-16 h-16 border-4 border-white/20">
              <AvatarFallback className="bg-white text-blue-500 text-xl font-bold">
                JD
              </AvatarFallback>
            </Avatar>
            <div>
              <h1 className="text-2xl font-bold">John Doe</h1>
              <p className="text-blue-100">john.doe@email.com</p>
              <Badge className="mt-1 bg-white/20 text-white border-0">
                Premium Member
              </Badge>
            </div>
          </div>
        </div>
      </div>

      <div className="p-4 space-y-6">
        {/* Quick Stats */}
        <div className="grid grid-cols-2 gap-3">
          {stats.map((stat, index) => {
            const Icon = stat.icon;
            return (
              <Card key={index} className="p-4 text-center">
                <Icon className={`${stat.color} mx-auto mb-2`} size={24} />
                <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                <p className="text-xs text-gray-600">{stat.label}</p>
              </Card>
            );
          })}
        </div>

        {/* Current Preferences Summary */}
        <Card className="p-4">
          <div className="flex items-center justify-between mb-3">
            <h3 className="font-semibold flex items-center gap-2">
              <Settings size={20} />
              Current Preferences
            </h3>
            <Button variant="ghost" size="sm" onClick={onEditPreferences}>
              <Edit size={16} className="mr-1" />
              Edit
            </Button>
          </div>
          
          <div className="space-y-3">
            <div className="flex justify-between">
              <span className="text-gray-600">Dietary Style</span>
              <div className="flex gap-1">
                {userPreferences?.dietaryRestrictions?.slice(0, 2).map((diet: string, index: number) => (
                  <Badge key={index} variant="secondary" className="text-xs">
                    {diet}
                  </Badge>
                ))}
                {userPreferences?.dietaryRestrictions?.length > 2 && (
                  <Badge variant="secondary" className="text-xs">
                    +{userPreferences.dietaryRestrictions.length - 2}
                  </Badge>
                )}
              </div>
            </div>
            
            <div className="flex justify-between">
              <span className="text-gray-600">Primary Goals</span>
              <div className="flex gap-1">
                {userPreferences?.goals?.slice(0, 2).map((goal: string, index: number) => (
                  <Badge key={index} variant="outline" className="text-xs">
                    {goal}
                  </Badge>
                ))}
              </div>
            </div>
            
            <div className="flex justify-between">
              <span className="text-gray-600">Cooking Time</span>
              <span className="font-medium">{userPreferences?.cookingTime || 30} min max</span>
            </div>
            
            <div className="flex justify-between">
              <span className="text-gray-600">Household Size</span>
              <span className="font-medium">{userPreferences?.servings || 2} people</span>
            </div>
          </div>
        </Card>

        {/* Achievements */}
        <Card className="p-4">
          <h3 className="font-semibold mb-3 flex items-center gap-2">
            <span className="text-xl">🏆</span>
            Achievements
          </h3>
          
          <div className="space-y-3">
            {achievements.map((achievement, index) => (
              <div key={index} className="flex items-center gap-3 p-3 bg-yellow-50 rounded-lg border border-yellow-200">
                <span className="text-2xl">{achievement.emoji}</span>
                <div>
                  <h4 className="font-medium text-gray-900">{achievement.name}</h4>
                  <p className="text-sm text-gray-600">{achievement.description}</p>
                </div>
              </div>
            ))}
          </div>
        </Card>

        {/* Notification Settings */}
        <Card className="p-4">
          <h3 className="font-semibold mb-3 flex items-center gap-2">
            <Bell size={20} />
            Notifications
          </h3>
          
          <div className="space-y-3">
            {[
              { key: 'mealReminders', label: 'Meal prep reminders', description: 'Get notified when it\'s time to prep' },
              { key: 'shoppingLists', label: 'Shopping list updates', description: 'Updates when new items are added' },
              { key: 'nutritionTips', label: 'Nutrition tips', description: 'Weekly health and nutrition advice' },
              { key: 'weeklyPlans', label: 'Weekly plan ready', description: 'When your new meal plan is generated' }
            ].map(({ key, label, description }) => (
              <div key={key} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium">{label}</p>
                  <p className="text-sm text-gray-600">{description}</p>
                </div>
                <Switch
                  checked={notifications[key as keyof typeof notifications]}
                  onCheckedChange={(checked) => setNotifications({ ...notifications, [key]: checked })}
                />
              </div>
            ))}
          </div>
        </Card>

        {/* Account Actions */}
        <Card className="p-4">
          <h3 className="font-semibold mb-3">Account</h3>
          
          <div className="space-y-2">
            <Button variant="ghost" className="w-full justify-start" size="sm">
              <HelpCircle size={16} className="mr-2" />
              Help & Support
            </Button>
            <Button variant="ghost" className="w-full justify-start" size="sm">
              <Settings size={16} className="mr-2" />
              Account Settings
            </Button>
            <Button variant="ghost" className="w-full justify-start text-red-600 hover:text-red-700 hover:bg-red-50" size="sm">
              <LogOut size={16} className="mr-2" />
              Sign Out
            </Button>
          </div>
        </Card>

        {/* App Info */}
        <div className="text-center text-gray-500 text-sm pt-4">
          <p>Meal Planner v2.1.0</p>
          <p>Made with ❤️ for healthy eating</p>
        </div>
      </div>
    </div>
  );
}