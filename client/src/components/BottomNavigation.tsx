import { Home, Calendar, ShoppingCart, User, Plus } from "lucide-react";

interface BottomNavigationProps {
  activeTab: string;
  onTabChange: (tab: string) => void;
}

export function BottomNavigation({ activeTab, onTabChange }: BottomNavigationProps) {
  const tabs = [
    { id: "home", icon: Home, label: "Home" },
    { id: "meal-plan", icon: Calendar, label: "Meal Plan" },
    { id: "add", icon: Plus, label: "Generate" },
    { id: "shopping", icon: ShoppingCart, label: "Shopping" },
    { id: "profile", icon: User, label: "Profile" }
  ];

  return (
    <div className="fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 safe-area-inset-bottom">
      <div className="flex justify-around items-center px-2 py-2">
        {tabs.map((tab) => {
          const Icon = tab.icon;
          const isActive = activeTab === tab.id;
          const isGenerate = tab.id === "add";
          
          return (
            <button
              key={tab.id}
              onClick={() => onTabChange(tab.id)}
              className={`flex flex-col items-center justify-center p-2 rounded-lg transition-all duration-200 ${
                isGenerate
                  ? "bg-blue-500 text-white shadow-lg scale-110"
                  : isActive
                  ? "text-blue-500"
                  : "text-gray-400"
              }`}
            >
              <Icon size={isGenerate ? 24 : 20} />
              <span className={`text-xs mt-1 ${isGenerate ? "font-medium" : ""}`}>
                {tab.label}
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}