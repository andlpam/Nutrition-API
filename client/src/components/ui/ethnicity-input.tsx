import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './card';
import { Label } from './label';
import { Button } from './button';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './select';

// Define the shape of the options we expect
export interface UserEthnicity {
  value: string;
  label: string;
}

interface EthnicityInputProps {
  options: UserEthnicity[]; // ADD: We now require an array of options
  onValueChange?: (value: string | null) => void; // CHANGE: The value is now a generic string
  initialValue?: string | null; // CHANGE: The initial value is also a string
}

export function EthnicityInput({ options, onValueChange, initialValue }: EthnicityInputProps) {
  // The state now holds a simple string or null
  const [selectedValue, setSelectedValue] = useState<string | null>(initialValue || null);

  const handleChange = (value: string) => {
    setSelectedValue(value);
    onValueChange?.(value);
  };

  const handleClear = () => {
    setSelectedValue(null);
    onValueChange?.(null);
  };

  const isValid = selectedValue !== null;

  return (
    <Card className="w-full max-w-md mx-auto">
      <CardHeader className="pb-3">
        <CardTitle className="text-center">Ethnicity</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="space-y-2">
          <Label htmlFor="ethnicity-select">Select your ethnicity</Label>
          <Select 
            value={selectedValue || ""} 
            onValueChange={handleChange}
          >
            <SelectTrigger 
              id="ethnicity-select"
              className={`${isValid ? 'border-green-500 focus:ring-green-500' : ''}`}
            >
              <SelectValue placeholder="Choose your ethnicity..." />
            </SelectTrigger>
            <SelectContent>
              {/* We now map over the 'options' prop */}
              {options.map((option) => (
                <SelectItem key={option.value} value={option.value}>
                  {option.label}
                </SelectItem>
              ))}
            </SelectContent>
          </Select>
          
          {isValid && (
            <p className="text-green-600">
              Selected: {selectedValue}
            </p>
          )}
        </div>
        
        <div className="flex gap-2">
          <Button 
            variant="outline" 
            onClick={handleClear}
            className="flex-1"
            disabled={!selectedValue}
          >
            Clear
          </Button>
          <Button 
            className="flex-1"
            disabled={!isValid}
          >
            Confirm
          </Button>
        </div>
        
        <div className="text-center">
          <p className="text-muted-foreground">
            This information helps provide more accurate health calculations and recommendations.
          </p>
        </div>
      </CardContent>
    </Card>
  );
}