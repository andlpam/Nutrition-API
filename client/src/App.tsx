import { useState } from "react";
import { MealPlannerOnboarding } from "./components/MealPlannerOnboarding";
import { Dashboard } from "./components/Dashboard";
import { MealPlanView } from "./components/MealPlanView";
import { ShoppingList } from "./components/ShoppingList";
import { GeneratePlan } from "./components/GeneratePlan";
import { UserProfile } from "./components/UserProfile";
import { BottomNavigation } from "./components/BottomNavigation";
import { LoginScreen } from "./components/LoginScreen";

export default function App() {
  const [currentScreen, setCurrentScreen] = useState<string>("login");
  const [activeTab, setActiveTab] = useState<string>("home");
  const [userPreferences, setUserPreferences] = useState<any>(null);
  const [isLoggedIn, setIsLoggedIn] = useState<boolean>(false);

  const handleLogin = () => {
    setIsLoggedIn(true);
    setCurrentScreen("onboarding");
  }
  const handleOnboardingComplete = (preferences: any) => {
    setUserPreferences(preferences);
    setCurrentScreen("main");
    setActiveTab("home");
  };

  const handleTabChange = (tab: string) => {
    setActiveTab(tab);
    
    // Map tabs to screens
    const screenMap = {
      "home": "dashboard",
      "meal-plan": "meal-plan",
      "add": "generate",
      "shopping": "shopping",
      "profile": "profile"
    };
    
    setCurrentScreen(screenMap[tab as keyof typeof screenMap] || "dashboard");
  };

  const handleGenerateNewPlan = () => {
    setActiveTab("add");
    setCurrentScreen("generate");
  };

  const handleGeneratePlan = (options: any) => {
    // In a real app, this would send the options to your backend
    console.log("Generating plan with options:", options);
    
    // Simulate successful generation and navigate to meal plan view
    setActiveTab("meal-plan");
    setCurrentScreen("meal-plan");
  };

  const handleEditPreferences = () => {
    setCurrentScreen("onboarding");
  };
  // Show login screen if not logged in
  if (!isLoggedIn || currentScreen === "login") {
    return (
      <div className="max-w-md mx-auto min-h-screen bg-white">
        <LoginScreen onLogin={handleLogin} />
      </div>
    );
  }

  // Show onboarding if no user preferences or specifically navigated there
  if (!userPreferences || currentScreen === "onboarding") {
    return (
      <div className="max-w-md mx-auto min-h-screen bg-white">
        <MealPlannerOnboarding onComplete={handleOnboardingComplete} />
      </div>
    );
  }

  const renderScreen = () => {
    switch (currentScreen) {
      case "dashboard":
        return (
          <Dashboard 
            userPreferences={userPreferences}
            onGenerateNewPlan={handleGenerateNewPlan}
          />
        );
      case "meal-plan":
        return <MealPlanView />;
      case "shopping":
        return <ShoppingList />;
      case "generate":
        return <GeneratePlan onGenerate={handleGeneratePlan} />;
      case "profile":
        return (
          <UserProfile 
            userPreferences={userPreferences}
            onEditPreferences={handleEditPreferences}
          />
        );
      default:
        return (
          <Dashboard 
            userPreferences={userPreferences}
            onGenerateNewPlan={handleGenerateNewPlan}
          />
        );
    }
  };

  return (
    <div className="max-w-md mx-auto min-h-screen bg-white relative">
      {renderScreen()}
      <BottomNavigation 
        activeTab={activeTab}
        onTabChange={handleTabChange}
      />
    </div>
  );
}