import { useEffect, useState, useRef } from "react";
import { ChefHat, Clock, Loader2 } from "lucide-react";
import { Card } from "./ui/card";

interface MealPlanLoadingProps {
  onComplete: () => void;
}

export function MealPlanLoading({ onComplete }: MealPlanLoadingProps) {
  const [progress, setProgress] = useState(0);
  const [currentStep, setCurrentStep] = useState(0);
  const onCompleteRef = useRef(onComplete);
  
  // Update the ref when onComplete changes
  useEffect(() => {
    onCompleteRef.current = onComplete;
  }, [onComplete]);

  const steps = [
    "Analyzing your preferences...",
    "Finding perfect recipes...",
    "Calculating nutrition...",
    "Generating your meal plan..."
  ];

  useEffect(() => {
    let completed = false;
    
    const timer = setInterval(() => {
      setProgress(prev => {
        if (prev >= 100 && !completed) {
          completed = true;
          setTimeout(() => {
            onCompleteRef.current();
          }, 500);
          return 100;
        }
        
        const newProgress = prev + 2;
        setCurrentStep(Math.floor(newProgress / 25));
        return newProgress;
      });
    }, 100);

    return () => {
      clearInterval(timer);
      completed = true;
    };
  }, []);

  return (
    <div className="flex flex-col min-h-screen bg-gray-50 p-4">
      {/* Header */}
      <div className="flex items-center justify-between mb-6 pt-2">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-primary rounded-full flex items-center justify-center">
            <ChefHat className="w-5 h-5 text-white" />
          </div>
          <div>
            <h1>Creating Your Plan</h1>
            <p className="text-muted-foreground">Please wait...</p>
          </div>
        </div>
      </div>

      {/* Progress Section */}
      <div className="mb-8">
        <div className="flex items-center gap-3 mb-4">
          <Loader2 className="w-5 h-5 animate-spin text-primary" />
          <span>{steps[currentStep] || steps[steps.length - 1]}</span>
        </div>
        
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div 
            className="bg-primary h-2 rounded-full transition-all duration-300 ease-out"
            style={{ width: `${progress}%` }}
          />
        </div>
        <p className="text-right mt-2 text-muted-foreground">{progress}%</p>
      </div>

      {/* Mockup Meal Plan Preview */}
      <div className="flex-1">
        <h2 className="mb-4">Your Meal Plan Preview</h2>
        
        <div className="space-y-4">
          {/* Today's meals preview */}
          <Card className="p-4">
            <div className="flex items-center gap-3 mb-3">
              <Clock className="w-4 h-4 text-muted-foreground" />
              <span>Today</span>
            </div>
            
            <div className="space-y-3">
              {/* Breakfast */}
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg">
                <div className="w-12 h-12 bg-gray-300 rounded-lg animate-pulse" />
                <div className="flex-1">
                  <div className="h-4 bg-gray-300 rounded animate-pulse mb-2" />
                  <div className="h-3 bg-gray-200 rounded animate-pulse w-3/4" />
                </div>
              </div>
              
              {/* Lunch */}
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg">
                <div className="w-12 h-12 bg-gray-300 rounded-lg animate-pulse" />
                <div className="flex-1">
                  <div className="h-4 bg-gray-300 rounded animate-pulse mb-2" />
                  <div className="h-3 bg-gray-200 rounded animate-pulse w-2/3" />
                </div>
              </div>
              
              {/* Dinner */}
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg">
                <div className="w-12 h-12 bg-gray-300 rounded-lg animate-pulse" />
                <div className="flex-1">
                  <div className="h-4 bg-gray-300 rounded animate-pulse mb-2" />
                  <div className="h-3 bg-gray-200 rounded animate-pulse w-4/5" />
                </div>
              </div>
            </div>
          </Card>

          {/* Upcoming days preview */}
          <div className="grid grid-cols-2 gap-3">
            {["Tomorrow", "Wednesday", "Thursday", "Friday"].map((day) => (
              <Card key={day} className="p-3">
                <h4 className="mb-2">{day}</h4>
                <div className="space-y-2">
                  <div className="h-3 bg-gray-200 rounded animate-pulse" />
                  <div className="h-3 bg-gray-200 rounded animate-pulse w-3/4" />
                  <div className="h-3 bg-gray-200 rounded animate-pulse w-1/2" />
                </div>
              </Card>
            ))}
          </div>
        </div>
      </div>

      {/* Loading message */}
      <div className="text-center py-6">
        <p className="text-muted-foreground">
          We're creating a personalized meal plan just for you!
        </p>
      </div>
    </div>
  );
}