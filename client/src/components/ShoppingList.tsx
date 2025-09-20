import { useState } from "react";
import { Check, Plus, Trash2, ShoppingCart, Package } from "lucide-react";
import { Card } from "./ui/card";
import { Button } from "./ui/button";
import { Input } from "./ui/input";
import { Badge } from "./ui/badge";
import { Checkbox } from "./ui/checkbox";

interface ShoppingItem {
  id: string;
  name: string;
  category: string;
  quantity: string;
  isChecked: boolean;
  mealSource?: string;
}

export function ShoppingList() {
  const [items, setItems] = useState<ShoppingItem[]>([
    { id: "1", name: "Salmon fillet", category: "Protein", quantity: "2 pieces", isChecked: false, mealSource: "Grilled Salmon" },
    { id: "2", name: "Mixed berries", category: "Fruits", quantity: "1 cup", isChecked: true, mealSource: "Berry Smoothie Bowl" },
    { id: "3", name: "Quinoa", category: "Grains", quantity: "1 cup", isChecked: false, mealSource: "Quinoa Bowl" },
    { id: "4", name: "Greek yogurt", category: "Dairy", quantity: "1 container", isChecked: false, mealSource: "Berry Smoothie Bowl" },
    { id: "5", name: "Chickpeas", category: "Protein", quantity: "1 can", isChecked: false, mealSource: "Quinoa Bowl" },
    { id: "6", name: "Cucumber", category: "Vegetables", quantity: "2 pieces", isChecked: false, mealSource: "Quinoa Bowl" },
    { id: "7", name: "Broccoli", category: "Vegetables", quantity: "1 head", isChecked: false, mealSource: "Grilled Salmon" },
    { id: "8", name: "Olive oil", category: "Pantry", quantity: "1 bottle", isChecked: true },
  ]);
  
  const [newItem, setNewItem] = useState("");

  const categories = ["Protein", "Vegetables", "Fruits", "Dairy", "Grains", "Pantry"];
  
  const toggleItem = (id: string) => {
    setItems(items.map(item => 
      item.id === id ? { ...item, isChecked: !item.isChecked } : item
    ));
  };

  const addItem = () => {
    if (newItem.trim()) {
      const item: ShoppingItem = {
        id: Date.now().toString(),
        name: newItem.trim(),
        category: "Pantry",
        quantity: "1",
        isChecked: false
      };
      setItems([...items, item]);
      setNewItem("");
    }
  };

  const removeItem = (id: string) => {
    setItems(items.filter(item => item.id !== id));
  };

  const getItemsByCategory = (category: string) => {
    return items.filter(item => item.category === category);
  };

  const checkedCount = items.filter(item => item.isChecked).length;
  const totalCount = items.length;
  const progressPercentage = totalCount > 0 ? (checkedCount / totalCount) * 100 : 0;

  return (
    <div className="min-h-screen bg-gray-50 pb-20">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="p-4">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
                <ShoppingCart size={24} />
                Shopping List
              </h1>
              <p className="text-gray-600">
                {checkedCount} of {totalCount} items checked
              </p>
            </div>
            <Badge variant="secondary" className="bg-blue-100 text-blue-800">
              This Week
            </Badge>
          </div>

          {/* Progress */}
          <div className="w-full bg-gray-200 rounded-full h-2 mb-4">
            <div 
              className="bg-green-500 h-2 rounded-full transition-all duration-300"
              style={{ width: `${progressPercentage}%` }}
            />
          </div>

          {/* Add new item */}
          <div className="flex gap-2">
            <Input
              placeholder="Add item to list..."
              value={newItem}
              onChange={(e) => setNewItem(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && addItem()}
              className="flex-1"
            />
            <Button onClick={addItem} size="sm">
              <Plus size={16} />
            </Button>
          </div>
        </div>
      </div>

      <div className="p-4 space-y-4">
        {/* Shopping by category */}
        {categories.map(category => {
          const categoryItems = getItemsByCategory(category);
          if (categoryItems.length === 0) return null;

          return (
            <Card key={category} className="p-4">
              <div className="flex items-center gap-2 mb-3">
                <Package size={16} className="text-gray-500" />
                <h3 className="font-semibold text-gray-900">{category}</h3>
                <Badge variant="outline" className="text-xs">
                  {categoryItems.length}
                </Badge>
              </div>

              <div className="space-y-3">
                {categoryItems.map(item => (
                  <div 
                    key={item.id}
                    className={`flex items-center gap-3 p-3 rounded-lg transition-all duration-200 ${
                      item.isChecked 
                        ? 'bg-green-50 opacity-60' 
                        : 'bg-white border border-gray-100'
                    }`}
                  >
                    <Checkbox
                      checked={item.isChecked}
                      onCheckedChange={() => toggleItem(item.id)}
                      className="flex-shrink-0"
                    />
                    
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between">
                        <span className={`font-medium ${
                          item.isChecked ? 'line-through text-gray-500' : 'text-gray-900'
                        }`}>
                          {item.name}
                        </span>
                        <span className="text-sm text-gray-500 ml-2">
                          {item.quantity}
                        </span>
                      </div>
                      {item.mealSource && (
                        <p className="text-xs text-gray-500 mt-1">
                          For: {item.mealSource}
                        </p>
                      )}
                    </div>

                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => removeItem(item.id)}
                      className="flex-shrink-0 text-gray-400 hover:text-red-500"
                    >
                      <Trash2 size={16} />
                    </Button>
                  </div>
                ))}
              </div>
            </Card>
          );
        })}

        {/* Quick add suggestions */}
        <Card className="p-4">
          <h3 className="font-semibold mb-3">Suggested Additions</h3>
          <div className="flex flex-wrap gap-2">
            {["Garlic", "Lemon", "Onions", "Herbs", "Spices"].map(suggestion => (
              <Badge
                key={suggestion}
                variant="outline"
                className="cursor-pointer hover:bg-gray-100"
                onClick={() => {
                  const item: ShoppingItem = {
                    id: Date.now().toString(),
                    name: suggestion,
                    category: "Pantry",
                    quantity: "1",
                    isChecked: false
                  };
                  setItems([...items, item]);
                }}
              >
                <Plus size={12} className="mr-1" />
                {suggestion}
              </Badge>
            ))}
          </div>
        </Card>

        {/* Summary */}
        <Card className="p-4 bg-blue-50 border-blue-200">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="font-semibold text-blue-900">Ready to shop?</h3>
              <p className="text-sm text-blue-700">
                {totalCount - checkedCount} items remaining
              </p>
            </div>
            <Button className="bg-blue-500 hover:bg-blue-600">
              Start Shopping
            </Button>
          </div>
        </Card>
      </div>
    </div>
  );
}