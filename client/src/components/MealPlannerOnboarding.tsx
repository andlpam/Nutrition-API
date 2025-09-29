import { useState } from "react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Badge } from "./ui/badge";
import { Input } from "./ui/input";
import { BodyFatInput } from "./ui/body-fat-input";
import { HeightWeightInput, HeightWeightData} from "./ui/height-weight-input";
import { EthnicityInput, UserEthnicity} from "./ui/ethnicity-input"
import { Label } from "./ui/label";
import { Slider } from "./ui/slider";
import { CheckCircle2, Circle, ChevronRight, User } from "lucide-react";
import {getAllEnums} from "../services/enums";
import { number } from "zod";
interface OnboardingData {
  userSex: string;//1.
  userAge: number;//2.
  userEthnicity: { value: string; label: string; };//NEW
  dietaryApproach: string[];//3
  goals: string[];
  trainingTypes: string[];
  activityLevel : number;
  allergies: string[];
  bodyFatPercentage: number | null,
  heightAndWeight: HeightWeightData;
  //cookingTime: number;
  //servings: number;
  //budget: string;
}

const enums = await getAllEnums();

interface MealPlannerOnboardingProps {
  onComplete: (data: OnboardingData) => void;
}

export function MealPlannerOnboarding({ onComplete }: MealPlannerOnboardingProps) {
  const ethnicityOptions = Object.values(enums?.UserEthnicity ?? {}).map(
    (ethnicity) => ({
      value: ethnicity,
      label: ethnicity,
    })
  );
  const [step, setStep] = useState(1);
  const [data, setData] = useState<OnboardingData>({
    userSex: "Male",
    userEthnicity: ethnicityOptions[0],
    heightAndWeight: { height: null, weight: null },
    userAge: 18,
    dietaryApproach: [],
    goals: [],
    trainingTypes: [],
    activityLevel: 1,
    allergies: [],
    bodyFatPercentage: null,
    //cookingTime: 30,
    //servings: 2,
    //budget: "moderate",
  });

  const numberOfQuestions = Object.keys(data).length;
  const cautionItems = [...Object.values(enums?.CautionLabel ?? []), ...Object.values(enums?.Allergens ?? [])];
  const allCautionItems = [...new Set(cautionItems)].filter((item) => item != "Egg" && item != "Nuts");

  /*
  const budgetOptions = [
    { value: "low", label: "Budget-friendly", description: "$5-8 per serving" },
    { value: "moderate", label: "Moderate", description: "$8-12 per serving" },
    { value: "high", label: "Premium", description: "$12+ per serving" }
  ];*/

  const toggleSelection = (array: string[], item: string) => {
    return array.includes(item)
      ? array.filter(i => i !== item)
      : [...array, item];
  };

  const handleNext = () => {
    if (step < numberOfQuestions) {
      setStep(step + 1);
    } else {
      onComplete(data);
    }
  };

  const renderStep = () => {
    switch (step) {
      case 1:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What is your sex?
              </h2>
              <p className="text-gray-600">
                This information helps us tailor your meal plans
              </p>
            </div>
            
            <div className="flex justify-center gap-4 pt-4">
              {Object.values(enums?.UserSex ?? []).map((option) => (
                <Badge
                  key={option}
                  variant={data.userSex === option ? "default" : "outline"}
                  className="px-8 py-4 text-base cursor-pointer transition-all duration-200 hover:scale-105"
                  onClick={() => setData({ ...data, userSex: option })}
                >
                  {/* Pode traduzir aqui se quiser, ex: {option === 'Male' ? 'Masculino' : 'Feminino'} */}
                  {option} 
                </Badge>
              ))}
            </div>
          </div>
        );
      
      case 2:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What is your height and weight?
              </h2>
              <p className="text-gray-600">
                This information helps us with the calories calculation and size of portions.
              </p>
            </div>
            
            <div className="flex justify-center gap-4 pt-4">
              <HeightWeightInput
                onValueChange={(value) => setData({ ...data, heightAndWeight: value })}
                initialHeight={data.heightAndWeight.height}
                initialWeight={data.heightAndWeight.weight}
              />
            </div>
          </div>
        );

      case 3:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What is your ethnicity?
              </h2>
              <p className="text-gray-600">
                This information helps us tailor your meal plans with greater accuracy.
              </p>
            </div>
            
            <div className="flex justify-center gap-4 pt-4">
              <EthnicityInput
                options={ethnicityOptions}
                initialValue={data.userEthnicity["value"]}
                onValueChange={(value) =>
                  setData({ ...data, userEthnicity: { value: value ?? "", label: value ?? "" } })
                }
              />
            </div>
          </div>
        );
      case 4:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                How old are you?
              </h2>
              <p className="text-gray-600">
                This helps us better calculate your nutritional needs.
              </p>
            </div>
            
            <div className="pt-4">
              <Label className="text-base mb-3 block text-center">
                Selected age: <span className="font-bold">{data.userAge} years</span>
              </Label>
              <Slider
                value={[data.userAge]} // The slider value is an array
                // onValueChange returns an array, so we use value[0]
                onValueChange={(value:number[]) => setData({ ...data, userAge: value[0] })}
                max={100}   // Maximum age
                min={14}   // Minimum age
                step={1}   // Increment by 1 year
                className="w-full"
              />
              <div className="flex justify-between text-sm text-gray-500 mt-2">
                <span>14 years</span>
                <span>100 years</span>
              </div>
            </div>
          </div>
        );
      case 5:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What's your dietary approach?
              </h2>
              <p className="text-gray-600">
                Select one that applies to you
              </p>
            </div>
            
            <div className="grid grid-cols-2 gap-3">
              {Object.values(enums?.DietaryApproach ?? []).map((option) => (
                <Badge
                  key={option}
                  variant={data.dietaryApproach.includes(option) ? "default" : "outline"}
                  className="p-3 justify-center cursor-pointer transition-all duration-200 hover:scale-105"
                  onClick={() => setData({
                    ...data,
                    dietaryApproach: toggleSelection(data.dietaryApproach, option)
                  })}
                >
                  {option}
                </Badge>
              ))}
            </div>
          </div>
        );

      case 6:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What are your goals?
              </h2>
              <p className="text-gray-600">
                Help us personalize your meal plans
              </p>
            </div>
            
            <div className="grid grid-cols-2 gap-3">
              {Object.values(enums?.UserObjective ?? []).map((goal) => (
                <Badge
                  key={goal}
                  variant={data.goals.includes(goal) ? "default" : "outline"}
                  className="p-3 justify-center cursor-pointer transition-all duration-200 hover:scale-105"
                  onClick={() => setData({
                    ...data,
                    goals: toggleSelection(data.goals, goal)
                  })}
                >
                  {goal}
                </Badge>
              ))}
            </div>
          </div>
        );
      
      case 7:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What type of training do you do?
              </h2>
              <p className="text-gray-600">
                Help us creating your meal plans carefully
              </p>
            </div>
            
            <div className="grid grid-cols-2 gap-3">
              {Object.values(enums?.TrainingTypes ?? []).map((trainingType) => (
                <Badge
                  key={trainingType}
                  variant={data.trainingTypes.includes(trainingType) ? "default" : "outline"}
                  className="p-3 justify-center cursor-pointer transition-all duration-200 hover:scale-105"
                  onClick={() => setData({
                    ...data,
                    trainingTypes: toggleSelection(data.trainingTypes, trainingType)
                  })}
                >
                  {trainingType}
                </Badge>
              ))}
            </div>
          </div>
        );
      //Sempre que mete um activity level diferente ele explica la em cima
      case 8:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What's your activity level?
              </h2>
              <p className="text-gray-600">
                This helps us better calculate your nutritional needs.
              </p>
            </div>
            
            <div className="pt-4">
              <Label className="text-base mb-3 block text-center">
                Selected level of activity: <span className="font-bold">Level {data.activityLevel}</span>
              </Label>
              <Slider
                value={[data.activityLevel]} // The slider value is an array
                // onValueChange returns an array, so we use value[0]
                onValueChange={(value:number[]) => setData({ ...data, activityLevel: value[0] })}
                max={5}   // Maximum level
                min={1}   // Minimum level
                step={1}   // Increment by 1 level  
                className="w-full"
              />
              <div className="flex justify-between text-sm text-gray-500 mt-2">
                <span>Level 1</span>
                <span>Level 5</span>
              </div>
            </div>
          </div>
        );


        case 9:
          return (
            <div className="space-y-6">
              <div className="text-center">
                <h2 className="text-2xl font-bold text-gray-900 mb-2">
                  Any allergies or dislikes?
                </h2>
                <p className="text-gray-600">
                  We'll make sure to avoid these
                </p>
              </div>
              
              <div>
                <Label className="text-base mb-3 block">Allergies</Label>
                <div className="grid grid-cols-2 gap-2 mb-4">
                  {allCautionItems.map((allergy) => (
                    <Badge
                      key={allergy}
                      variant={data.allergies.includes(allergy) ? "destructive" : "outline"}
                      className="p-2 justify-center cursor-pointer transition-all duration-200"
                      onClick={() => setData({
                        ...data,
                        allergies: toggleSelection(data.allergies, allergy)
                      })}
                    >
                      {allergy}
                    </Badge>
                  ))}
                </div>
              </div>
            </div>
          );
   
          case 10:
          return (
            <div className="space-y-6">
              <div className="text-center">
                <h2 className="text-2xl font-bold text-gray-900 mb-2">
                  What's your body fat percentage level?
                </h2>
                <p className="text-gray-600">
                  This helps us better calculate do some nutritional adjustments.
                </p>
              </div>
              
              <div className="pt-4">
                <BodyFatInput
                  initialValue={data.bodyFatPercentage ?? undefined}
                  onValueChange={(value) => setData({ ...data, bodyFatPercentage: value })}
                />
              </div>
            </div>
          );
   
        default:
          return null;
      }
    };
    console.log(data);
    return (
      <div className="min-h-screen bg-gray-50 p-4">
        <div className="max-w-md mx-auto">
          <div className="mb-6">
            <div className="flex justify-between items-center mb-4">
              <h1 className="text-lg font-semibold">Meal Planner Setup</h1>
              <span className="text-sm text-gray-500">{step}/{numberOfQuestions}</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div 
                className="bg-blue-500 h-2 rounded-full transition-all duration-300"
                style={{ width: `${(step / numberOfQuestions) * 100}%` }}
              />
            </div>
          </div>
   
          <Card className="p-6 mb-6">
            {renderStep()}
          </Card>
   
          <Button 
            onClick={handleNext}
            className="w-full py-3 text-base"
            size="lg"
          >
            {step < numberOfQuestions ? (
              <>
                Continue
                <ChevronRight className="ml-2" size={20} />
              </>
            ) : (
              "Create My Meal Plan"
            )}
          </Button>
        </div>
      </div>
    );
   }


        /*
      case 7:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                Cooking preferences
              </h2>
              <p className="text-gray-600">
                Tell us about your cooking habits
              </p>
            </div>
            
            <div className="space-y-6">
              <div>
                <Label className="text-base mb-3 block">
                  How much time do you want to spend cooking? ({data.cookingTime} minutes)
                </Label>
                <Slider
                  value={[data.cookingTime]}
                  onValueChange={(value: number[]) => setData({ ...data, cookingTime: value[0] })}
                  max={120}
                  min={10}
                  step={10}
                  className="w-full"
                />
                <div className="flex justify-between text-sm text-gray-500 mt-2">
                  <span>10 min</span>
                  <span>Quick & Easy</span>
                  <span>120 min</span>
                </div>
              </div>

              <div>
                <Label className="text-base mb-3 block">
                  How many servings? ({data.servings} people)
                </Label>
                <Slider
                  value={[data.servings]}
                  onValueChange={(value: number[]) => setData({ ...data, servings: value[0] })}
                  max={8}
                  min={1}
                  step={1}
                  className="w-full"
                />
                <div className="flex justify-between text-sm text-gray-500 mt-2">
                  <span>1 person</span>
                  <span>Family size</span>
                  <span>8 people</span>
                </div>
              </div>
            </div>
          </div>
        );
      */
      /*
      case 8:
        return (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                What's your budget?
              </h2>
              <p className="text-gray-600">
                Choose your preferred price range
              </p>
            </div>
            
            <div className="space-y-3">
              {budgetOptions.map((option) => (
                <Card
                  key={option.value}
                  className={`p-4 cursor-pointer transition-all duration-200 hover:scale-105 ${
                    data.budget === option.value 
                      ? 'border-blue-500 bg-blue-50' 
                      : 'border-gray-200'
                  }`}
                  onClick={() => setData({ ...data, budget: option.value })}
                >
                  <div className="flex items-center justify-between">
                    <div>
                      <h3 className="font-semibold text-gray-900">{option.label}</h3>
                      <p className="text-gray-600 text-sm">{option.description}</p>
                    </div>
                    {data.budget === option.value ? (
                      <CheckCircle2 className="text-blue-500" size={20} />
                    ) : (
                      <Circle className="text-gray-300" size={20} />
                    )}
                  </div>
                </Card>
              ))}
            </div>
          </div>
        );
      */