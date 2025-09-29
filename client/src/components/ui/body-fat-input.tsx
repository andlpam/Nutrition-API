import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './card';
import { Input } from './input';
import { Label } from './label';
import { Button } from './button';

interface BodyFatInputProps {
  onValueChange?: (value: number | null) => void;
  initialValue?: number;
}

export function BodyFatInput({ onValueChange, initialValue }: BodyFatInputProps) {
  const [value, setValue] = useState<string>(initialValue?.toString() || '');
  const [error, setError] = useState<string>('');

  const validateBodyFat = (input: string): string => {
    if (!input.trim()) return '';
    
    const num = parseFloat(input);
    if (isNaN(num)) return 'Please enter a valid number';
    if (num < 3) return 'Body fat percentage should be at least 3%';
    if (num > 50) return 'Body fat percentage should not exceed 50%';
    if (input.includes('.') && input.split('.')[1]?.length > 1) {
      return 'Please use only one decimal place';
    }
    
    return '';
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = e.target.value;
    
    // Allow empty string, numbers, and one decimal point
    if (newValue === '' || /^\d*\.?\d*$/.test(newValue)) {
      setValue(newValue);
      const validationError = validateBodyFat(newValue);
      setError(validationError);
      
      if (!validationError && newValue.trim()) {
        onValueChange?.(parseFloat(newValue));
      } else if (!newValue.trim()) {
        onValueChange?.(null);
      }
    }
  };

  const handleClear = () => {
    setValue('');
    setError('');
    onValueChange?.(null);
  };

  const isValid = value.trim() && !error;

  return (
    <Card className="w-full max-w-md mx-auto">
      <CardHeader className="pb-3">
        <CardTitle className="text-center">Body Fat Percentage</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="space-y-2">
          <Label htmlFor="body-fat-input">Enter your body fat percentage</Label>
          <div className="relative">
            <Input
              id="body-fat-input"
              type="text"
              inputMode="decimal"
              placeholder="e.g., 15.5"
              value={value}
              onChange={handleInputChange}
              className={`pr-8 ${error ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                isValid ? 'border-green-500 focus-visible:ring-green-500' : ''
              }`}
            />
            <span className="absolute right-3 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
              %
            </span>
          </div>
          {error && (
            <p className="text-destructive">{error}</p>
          )}
          {isValid && (
            <p className="text-green-600">Valid body fat percentage</p>
          )}
        </div>
        
        <div className="flex gap-2">
          <Button 
            variant="outline" 
            onClick={handleClear}
            className="flex-1"
            disabled={!value.trim()}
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
        
        <div className="text-center space-y-1">
          <p className="text-muted-foreground">
            Typical ranges:
          </p>
          <div className="grid grid-cols-2 gap-2 text-muted-foreground">
            <div>
              <p>Men: 10-20%</p>
              <p>Athletes: 6-13%</p>
            </div>
            <div>
              <p>Women: 16-25%</p>
              <p>Athletes: 14-20%</p>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}