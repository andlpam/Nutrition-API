import { Clock, Users, ChefHat } from "lucide-react";
import { Card } from "./ui/card";
import { Badge } from "./ui/badge";
import { ImageWithFallback } from "./figma/ImageWithFallback";

interface MealCardProps {
  id: string;
  name: string;
  image: string;
  prepTime: number;
  servings: number;
  calories: number;
  tags: string[];
  description: string;
  mealType: "breakfast" | "lunch" | "dinner" | "snack";
  onClick?: () => void;
}

export function MealCard({
  id,
  name,
  image,
  prepTime,
  servings,
  calories,
  tags,
  description,
  mealType,
  onClick
}: MealCardProps) {
  const mealTypeColors = {
    breakfast: "bg-orange-100 text-orange-800",
    lunch: "bg-green-100 text-green-800", 
    dinner: "bg-blue-100 text-blue-800",
    snack: "bg-purple-100 text-purple-800"
  };

  return (
    <Card 
      className="overflow-hidden bg-white shadow-sm border border-gray-100 active:scale-95 transition-transform duration-150"
      onClick={onClick}
    >
      <div className="relative">
        <ImageWithFallback
          src={image}
          alt={name}
          className="w-full h-48 object-cover"
        />
        <Badge 
          className={`absolute top-3 left-3 ${mealTypeColors[mealType]} border-0 capitalize`}
        >
          {mealType}
        </Badge>
        <div className="absolute top-3 right-3 bg-black/50 backdrop-blur-sm rounded-full px-2 py-1">
          <span className="text-white text-sm">{calories} cal</span>
        </div>
      </div>
      
      <div className="p-4">
        <h3 className="font-semibold text-gray-900 mb-2">{name}</h3>
        <p className="text-gray-600 text-sm mb-3 line-clamp-2">{description}</p>
        
        <div className="flex items-center gap-4 text-gray-500 text-sm mb-3">
          <div className="flex items-center gap-1">
            <Clock size={16} />
            <span>{prepTime} min</span>
          </div>
          <div className="flex items-center gap-1">
            <Users size={16} />
            <span>{servings} serving{servings > 1 ? 's' : ''}</span>
          </div>
          <div className="flex items-center gap-1">
            <ChefHat size={16} />
            <span>Easy</span>
          </div>
        </div>
        
        <div className="flex flex-wrap gap-1">
          {tags.slice(0, 3).map((tag, index) => (
            <Badge key={index} variant="secondary" className="text-xs">
              {tag}
            </Badge>
          ))}
          {tags.length > 3 && (
            <Badge variant="secondary" className="text-xs">
              +{tags.length - 3} more
            </Badge>
          )}
        </div>
      </div>
    </Card>
  );
}