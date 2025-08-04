from schemas.user_schemas import UserParametersInput, UserSex, UserEthnicity, UserActivity, UserObjective

ERROR = "The person is not a child or teenager, so Schofield equation is not applicable."
class TdeeCalcultor(UserParametersInput):
    
    def calc_bmr(self) -> float:
        
        def is_adult(self) -> bool:
            return self.age >= 18
        
        def miffin_st_jeor(self) -> float:
            if self.sex == UserSex.MALE:
                return 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
            else:
                return 10 * self.weight + 6.25 * self.height - 5 * self.age - 161

        def harris_benedict(self) -> float:
            if self.sex == UserSex.MALE:
                return 13.397 * self.weight + 4.799 * self.height - 5.677 * self.age + 88.362
            else:
                return 9.247 * self.weight + 3.098 * self.height - 4.330 * self.age + 447.593   
            
        def cunningham(self) -> float:
            if self.body_fat_percentage is None:
                raise ValueError("Body fat percentage is required for Cunningham equation.")
            else:
                ffm = self.weight * (1 - self.body_fat_percentage / 100)
                return 370 + (21.6 * ffm)
        #Para etnias diferentes de caucasian    
        def oxford_henry(self) -> float:
            if self.sex == UserSex.MALE:
                match self.age:
                    case age if age >= 18 and age <30:
                        return 15.057 * self.weight + 692.2
                    case age if age >= 30 and age <60:
                        return 11.472 * self.weight + 873.1
                    case age if age >= 60:
                        return 11.711 * self.weight + 587.7
                    case _:
                        raise ValueError(ERROR) 
            else:
                match self.age:
                    case age if age >= 18 and age <30:
                        return 14.818 * self.weight + 486.6
                    case age if age >= 30 and age <60:
                        return 8.126 * self.weight + 845.6
                    case age if age >= 60:
                        return 9.082 * self.weight + 658.5
                    case _:
                        raise ValueError(ERROR) 
        
        #para obesidade com problemas metabolicos
       # def pavlidou(self) -> float:
        
        #para populacoes doentes
        #def iren_jones(self) -> float:
        #para criancas
        def schofield(self) -> float:
            if self.sex == UserSex.MALE:
                match self.age:
                    case age if age < 3:
                        return 59.512 * self.weight - 30.4
                    case age if age < 10:
                        return 22.706 * self.weight + 504.3
                    case age if age < 18:
                        return 17.686 * self.weight + 658.2
                    case _:
                        raise ValueError(ERROR)
            else:
                match self.age:
                    case age if age < 3:
                        return 58.317 * self.weight - 31.1
                    case age if age < 10:
                        return 20.315 * self.weight + 485.9
                    case age if age < 18:
                        return 13.384 * self.weight + 692.6
                    case _:
                        raise ValueError(ERROR)
        if not is_adult(self):
            return schofield(self)
        else:
            if self.body_fat_percentage is not None:
                return cunningham(self)
            else:
                if self.ethnicity == UserEthnicity.WHITE_EUROPEAN or self.ethnicity == UserEthnicity.MIXED_FAMILY_ORIGIN or self.ethnicity == UserEthnicity.MIDDLE_EASTERN:
                    return miffin_st_jeor(self)
                else:
                    return oxford_henry(self)
    #Calculate the calories needed for the athlete to survive
    def calc_tdee(self) -> float:
        default_calories = self.calc_bmr() * self.activity
        match self.objective:
            case UserObjective.WEIGHT_GAIN:
                return default_calories + 300
            case UserObjective.WEIGHT_LOSS:
                return default_calories - 300
            case UserObjective.MAINTENANCE | UserObjective.PERFORMANCE:
                return default_calories  