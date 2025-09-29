import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './card';
import { Input } from './input';
import { Label } from './label';
import { Button } from './button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './tabs';

//Use the interface in other files
export interface HeightWeightData {
  height: number | null; // in cm
  weight: number | null; // in kg
}
//Interface for the inputs of the main function
interface HeightWeightInputProps {
  onValueChange?: (data: HeightWeightData) => void;
  initialHeight?: number | null; // in cm
  initialWeight?: number | null; // in kg
}

export function HeightWeightInput({ onValueChange, initialHeight, initialWeight }: HeightWeightInputProps) {
  // Height states
  const [heightUnit, setHeightUnit] = useState<'metric' | 'imperial'>('metric');
  const [heightCm, setHeightCm] = useState<string>(initialHeight?.toString() || '');
  const [heightFeet, setHeightFeet] = useState<string>('');
  const [heightInches, setHeightInches] = useState<string>('');
  const [heightError, setHeightError] = useState<string>('');
  
  // Weight states
  const [weightUnit, setWeightUnit] = useState<'metric' | 'imperial'>('metric');
  const [weightKg, setWeightKg] = useState<string>(initialWeight?.toString() || '');
  const [weightLbs, setWeightLbs] = useState<string>('');
  const [weightError, setWeightError] = useState<string>('');

  // Initialize imperial values if initial values provided
  React.useEffect(() => {
    if (initialHeight) {
      const feet = Math.floor(initialHeight / 30.48);
      const inches = Math.round((initialHeight - feet * 30.48) / 2.54);
      setHeightFeet(feet.toString());
      setHeightInches(inches.toString());
    }
    if (initialWeight) {
      setWeightLbs((initialWeight * 2.20462).toFixed(1));
    }
  }, [initialHeight, initialWeight]);

  const validateHeight = (cm: number): string => {
    if (cm < 100) return 'Height should be at least 100 cm (3\'3")';
    if (cm > 250) return 'Height should not exceed 250 cm (8\'2")';
    return '';
  };

  const validateWeight = (kg: number): string => {
    if (kg < 30) return 'Weight should be at least 30 kg (66 lbs)';
    if (kg > 300) return 'Weight should not exceed 300 kg (661 lbs)';
    return '';
  };

  const handleHeightCmChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    if (value === '' || /^\d*\.?\d*$/.test(value)) {
      setHeightCm(value);
      
      if (value.trim()) {
        const cm = parseFloat(value);
        if (!isNaN(cm)) {
          const error = validateHeight(cm);
          setHeightError(error);
          
          // Update imperial values
          const feet = Math.floor(cm / 30.48);
          const inches = Math.round((cm - feet * 30.48) / 2.54);
          setHeightFeet(feet.toString());
          setHeightInches(inches.toString());
          
          if (!error) {
            notifyChange(cm, getCurrentWeight());
          }
        }
      } else {
        setHeightError('');
        setHeightFeet('');
        setHeightInches('');
        notifyChange(null, getCurrentWeight());
      }
    }
  };

  const handleHeightImperialChange = (feet: string, inches: string) => {
    setHeightFeet(feet);
    setHeightInches(inches);
    
    if (feet.trim() || inches.trim()) {
      const feetNum = parseFloat(feet) || 0;
      const inchesNum = parseFloat(inches) || 0;
      const totalCm = feetNum * 30.48 + inchesNum * 2.54;
      
      const error = validateHeight(totalCm);
      setHeightError(error);
      setHeightCm(totalCm.toFixed(1));
      
      if (!error) {
        notifyChange(totalCm, getCurrentWeight());
      }
    } else {
      setHeightError('');
      setHeightCm('');
      notifyChange(null, getCurrentWeight());
    }
  };

  const handleWeightKgChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    if (value === '' || /^\d*\.?\d*$/.test(value)) {
      setWeightKg(value);
      
      if (value.trim()) {
        const kg = parseFloat(value);
        if (!isNaN(kg)) {
          const error = validateWeight(kg);
          setWeightError(error);
          
          // Update imperial value
          setWeightLbs((kg * 2.20462).toFixed(1));
          
          if (!error) {
            notifyChange(getCurrentHeight(), kg);
          }
        }
      } else {
        setWeightError('');
        setWeightLbs('');
        notifyChange(getCurrentHeight(), null);
      }
    }
  };

  const handleWeightLbsChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    if (value === '' || /^\d*\.?\d*$/.test(value)) {
      setWeightLbs(value);
      
      if (value.trim()) {
        const lbs = parseFloat(value);
        if (!isNaN(lbs)) {
          const kg = lbs / 2.20462;
          const error = validateWeight(kg);
          setWeightError(error);
          setWeightKg(kg.toFixed(1));
          
          if (!error) {
            notifyChange(getCurrentHeight(), kg);
          }
        }
      } else {
        setWeightError('');
        setWeightKg('');
        notifyChange(getCurrentHeight(), null);
      }
    }
  };

  const getCurrentHeight = (): number | null => {
    if (heightCm.trim()) {
      const cm = parseFloat(heightCm);
      return !isNaN(cm) ? cm : null;
    }
    return null;
  };

  const getCurrentWeight = (): number | null => {
    if (weightKg.trim()) {
      const kg = parseFloat(weightKg);
      return !isNaN(kg) ? kg : null;
    }
    return null;
  };

  const notifyChange = (height: number | null, weight: number | null) => {
    onValueChange?.({ height, weight });
  };

  const handleClear = () => {
    setHeightCm('');
    setHeightFeet('');
    setHeightInches('');
    setWeightKg('');
    setWeightLbs('');
    setHeightError('');
    setWeightError('');
    notifyChange(null, null);
  };

  const isHeightValid = heightCm.trim() && !heightError;
  const isWeightValid = weightKg.trim() && !weightError;
  const isValid = isHeightValid && isWeightValid;

  return (
    <Card className="w-full max-w-lg mx-auto">
      <CardHeader className="pb-3">
        <CardTitle className="text-center">Height & Weight</CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Height Section */}
        <div className="space-y-3">
          <Label>Height</Label>
          <Tabs value={heightUnit} onValueChange={(value: string) => setHeightUnit(value as 'metric' | 'imperial')}>
            <TabsList className="grid w-full grid-cols-2">
              <TabsTrigger value="metric">Metric (cm)</TabsTrigger>
              <TabsTrigger value="imperial">Imperial (ft/in)</TabsTrigger>
            </TabsList>
            <TabsContent value="metric" className="mt-3">
              <div className="relative">
                <Input
                  type="text"
                  inputMode="decimal"
                  placeholder="e.g., 175"
                  value={heightCm}
                  onChange={handleHeightCmChange}
                  className={`pr-12 ${heightError ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                    isHeightValid ? 'border-green-500 focus-visible:ring-green-500' : ''
                  }`}
                />
                <span className="absolute right-3 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
                  cm
                </span>
              </div>
            </TabsContent>
            <TabsContent value="imperial" className="mt-3">
              <div className="flex gap-2">
                <div className="relative flex-1">
                  <Input
                    type="text"
                    inputMode="numeric"
                    placeholder="5"
                    value={heightFeet}
                    onChange={(e) => handleHeightImperialChange(e.target.value, heightInches)}
                    className={`pr-8 ${heightError ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                      isHeightValid ? 'border-green-500 focus-visible:ring-green-500' : ''
                    }`}
                  />
                  <span className="absolute right-2 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
                    ft
                  </span>
                </div>
                <div className="relative flex-1">
                  <Input
                    type="text"
                    inputMode="numeric"
                    placeholder="9"
                    value={heightInches}
                    onChange={(e) => handleHeightImperialChange(heightFeet, e.target.value)}
                    className={`pr-8 ${heightError ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                      isHeightValid ? 'border-green-500 focus-visible:ring-green-500' : ''
                    }`}
                  />
                  <span className="absolute right-2 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
                    in
                  </span>
                </div>
              </div>
            </TabsContent>
          </Tabs>
          {heightError && (
            <p className="text-destructive">{heightError}</p>
          )}
        </div>

        {/* Weight Section */}
        <div className="space-y-3">
          <Label>Weight</Label>
          <Tabs value={weightUnit} onValueChange={(value: string) => setWeightUnit(value as 'metric' | 'imperial')}>
            <TabsList className="grid w-full grid-cols-2">
              <TabsTrigger value="metric">Metric (kg)</TabsTrigger>
              <TabsTrigger value="imperial">Imperial (lbs)</TabsTrigger>
            </TabsList>
            <TabsContent value="metric" className="mt-3">
              <div className="relative">
                <Input
                  type="text"
                  inputMode="decimal"
                  placeholder="e.g., 70"
                  value={weightKg}
                  onChange={handleWeightKgChange}
                  className={`pr-10 ${weightError ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                    isWeightValid ? 'border-green-500 focus-visible:ring-green-500' : ''
                  }`}
                />
                <span className="absolute right-3 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
                  kg
                </span>
              </div>
            </TabsContent>
            <TabsContent value="imperial" className="mt-3">
              <div className="relative">
                <Input
                  type="text"
                  inputMode="decimal"
                  placeholder="e.g., 154"
                  value={weightLbs}
                  onChange={handleWeightLbsChange}
                  className={`pr-12 ${weightError ? 'border-destructive focus-visible:ring-destructive' : ''} ${
                    isWeightValid ? 'border-green-500 focus-visible:ring-green-500' : ''
                  }`}
                />
                <span className="absolute right-3 top-1/2 transform -translate-y-1/2 text-muted-foreground pointer-events-none">
                  lbs
                </span>
              </div>
            </TabsContent>
          </Tabs>
          {weightError && (
            <p className="text-destructive">{weightError}</p>
          )}
        </div>

        {/* Success messages */}
        {isHeightValid && (
          <p className="text-green-600">Height: {heightCm} cm ({Math.floor(parseFloat(heightCm) / 30.48)}'{Math.round((parseFloat(heightCm) % 30.48) / 2.54)}")</p>
        )}
        {isWeightValid && (
          <p className="text-green-600">Weight: {weightKg} kg ({weightLbs} lbs)</p>
        )}

        {/* Action buttons */}
        <div className="flex gap-2">
          <Button 
            variant="outline" 
            onClick={handleClear}
            className="flex-1"
            disabled={!heightCm.trim() && !weightKg.trim()}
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
      </CardContent>
    </Card>
  );
}