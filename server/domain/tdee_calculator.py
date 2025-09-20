from server.schemas.enums import UserSex, UserEthnicity, UserObjective
from server.schemas.user_schemas import UserParametersInput
from server.schemas.mappings import UserActivityMap
from decimal import Decimal

ERROR = "The person is not a child or teenager, so Schofield equation is not applicable."
class TdeeCalcultor:
    
    def __init__(self, user_params: UserParametersInput):
        self.user = user_params
    
    def calc_bmr(self) -> Decimal:
        
        def is_adult(self) -> bool:
            return self.user.age >= 18
        
        def miffin_st_jeor(self) -> Decimal:
            if self.user.sex == UserSex.MALE:
                return Decimal(10) * self.user.weight_kg + Decimal(6.25) * self.user.height_cm - Decimal(5) * self.user.age + Decimal(5)
            else:
                return Decimal(10) * self.user.weight_kg + Decimal(6.25) * self.user.height_cm - Decimal(5) * self.user.age - Decimal(161)

        def harris_benedict(self) -> Decimal:
            if self.user.sex == UserSex.MALE:
                return Decimal(13.397) * self.user.weight_kg + Decimal(4.799) * self.user.height_cm - Decimal(5.677) * self.user.age + Decimal(88.362)
            else:
                return Decimal(9.247) * self.user.weight_kg + Decimal(3.098) * self.user.height_cm - Decimal(4.330) * self.user.age + Decimal(447.593)

        def cunningham(self) -> Decimal:
            if self.user.body_fat_percentage is None:
                raise ValueError("Body fat percentage is required for Cunningham equation.")
            else:
                ffm = self.user.weight_kg * (Decimal(1) - self.user.body_fat_percentage / Decimal(100))
                return Decimal(370) + (Decimal(21.6) * ffm)
        #Para etnias diferentes de caucasian    
        def oxford_henry(self) -> Decimal:
            if self.user.sex == UserSex.MALE:
                match self.user.age:
                    case age if age >= 18 and age <30:
                        return Decimal(15.057) * self.user.weight_kg + Decimal(692.2)
                    case age if age >= 30 and age <60:
                        return Decimal(11.472) * self.user.weight_kg + Decimal(873.1)
                    case age if age >= 60:
                        return Decimal(11.711) * self.user.weight_kg + Decimal(587.7)
                    case _:
                        raise ValueError(ERROR) 
            else:
                match self.user.age:
                    case age if age >= 18 and age <30:
                        return Decimal(14.818) * self.user.weight_kg + Decimal(486.6)
                    case age if age >= 30 and age <60:
                        return Decimal(8.126) * self.user.weight_kg + Decimal(845.6)
                    case age if age >= 60:
                        return Decimal(9.082) * self.user.weight_kg + Decimal(658.5)
                    case _:
                        raise ValueError(ERROR) 
        
        #para obesidade com problemas metabolicos
       # def pavlidou(self) -> float:
        
        #para populacoes doentes
        #def iren_jones(self) -> float:
        #para criancas
        def schofield(self) -> Decimal:
            if self.user.sex == UserSex.MALE:
                match self.user.age:
                    case age if age < 3:
                        return Decimal(59.512) * self.user.weight_kg - Decimal(30.4)
                    case age if age < 10:
                        return Decimal(22.706) * self.user.weight_kg + Decimal(504.3)
                    case age if age < 18:
                        return Decimal(17.686) * self.user.weight_kg + Decimal(658.2)
                    case _:
                        raise ValueError(ERROR)
            else:
                match self.user.age:
                    case age if age < 3:
                        return Decimal(58.317) * self.user.weight_kg - Decimal(31.1)
                    case age if age < 10:
                        return Decimal(20.315) * self.user.weight_kg + Decimal(485.9)  
                    case age if age < 18:
                        return Decimal(13.384) * self.user.weight_kg + Decimal(692.6)
                    case _:
                        raise ValueError(ERROR)
                    
        if not is_adult(self):
            return schofield(self)
        else:
            if self.user.body_fat_percentage is not None:
                return cunningham(self)
            else:
                if self.user.ethnicity == UserEthnicity.WHITE_EUROPEAN or self.user.ethnicity == UserEthnicity.MIXED_FAMILY_ORIGIN or self.user.ethnicity == UserEthnicity.MIDDLE_EASTERN:
                    return miffin_st_jeor(self)
                else:
                    return oxford_henry(self)
    #Calculate the calories needed for the athlete to survive
   
    
    def calc_tdee(self) -> Decimal:
        variance = Decimal(300)
        default_calories = self.calc_bmr() * Decimal(UserActivityMap[self.user.activity])
        match self.user.objective:
            case UserObjective.WEIGHT_GAIN:
                return default_calories + variance
            case UserObjective.WEIGHT_LOSS:
                return default_calories - variance
            case UserObjective.MAINTENANCE:
                return default_calories  