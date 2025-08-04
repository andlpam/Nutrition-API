# test_meal_plan_models.py
import unittest
import pytest
from pydantic import ValidationError

# Importe os modelos e enums dos seus ficheiros
from .src.schemas.edamam_receive_schemas import MealPlanRequest
from .src.schemas.enums import DietLabel, HealthLabel, MealType, DishType, CuisineType, NutrientTag

class TestMealPlanSchema(unittest.TestCase):

    def setUp(self):
        """Prepara os dados de exemplo que serão usados em múltiplos testes."""
        self.sample_request_data = {
            "size": 3,
            "plan": {
                "accept": {
                    "all": [
                        {"diet": ["balanced"]},
                        {"health": ["VEGETARIAN"]} # Teste de maiúsculas
                    ]
                },
                "fit": {
                    "ENERC_KCAL": {"min": 1800, "max": 2200},
                    "PROCNT": {"min": 50}
                },
                "sections": {
                    "Breakfast": {
                        "accept": {"meal": ["Breakfast"]}, # Teste de capitalização
                        "fit": {"FAT": {"max": 20}}
                    },
                    "Lunch": {
                        "accept": {"meal": ["Lunch"]},
                        "sections": {
                            "Main Course": {"accept": {"dish": ["Main course"]}}, # Teste com espaço
                            "Side Salad": {"accept": {"dish": ["Salad"]}}
                        }
                    },
                    "Dinner": {
                        "accept": {
                            "any": [
                                {"cuisine": ["Italian"]},
                                {"cuisine": ["Mexican"]}
                            ]
                        },
                        "fit": {"PROCNT": {"min": 30}}
                    }
                }
            }
        }

    def test_valid_sample_request_case_insensitive(self):
        """Testa que os dados de exemplo são validados com sucesso, ignorando o case."""
        try:
            meal_plan = MealPlanRequest.model_validate(self.sample_request_data)
            
            # Verifica alguns valores para garantir que a análise foi correta
            self.assertEqual(meal_plan.size, 3)
            self.assertEqual(meal_plan.plan.fit[NutrientTag.PROCNT].min, 50)
            
            # Verifica um predicado aninhado, acedendo ao .root
            overall_health_predicate = meal_plan.plan.accept.root.all[1].root
            self.assertEqual(overall_health_predicate.health[0], HealthLabel.VEGETARIAN)

            # Verifica uma secção aninhada
            lunch_main_dish = meal_plan.plan.sections["Lunch"].sections["Main Course"].accept.root.dish[0]
            self.assertEqual(lunch_main_dish, DishType.MAIN_COURSE)
            
            # Verifica um enum que foi passado com capitalização
            breakfast_meal_type = meal_plan.plan.sections["Breakfast"].accept.root.meal[0]
            self.assertEqual(breakfast_meal_type, MealType.BREAKFAST)

        except ValidationError as e:
            self.fail(f"A validação falhou inesperadamente:\n{e}")

    def test_invalid_size(self):
        """Testa que um 'size' não positivo levanta um erro de validação."""
        data = self.sample_request_data.copy()
        data["size"] = 0
        with pytest.raises(ValidationError, match="Input should be a positive integer"):
            MealPlanRequest.model_validate(data)

    def test_unknown_predicate_key(self):
        """Testa que uma chave desconhecida num predicado levanta um erro de validação."""
        data = self.sample_request_data.copy()
        data["plan"]["accept"] = {"comida_favorita": ["pizza"]}
        with pytest.raises(ValidationError, match="Unknown predicate key: comida_favorita"):
            MealPlanRequest.model_validate(data)

    def test_predicate_with_multiple_keys(self):
        """Testa que um predicado com mais de uma chave levanta um erro de validação."""
        data = self.sample_request_data.copy()
        data["plan"]["accept"] = {"health": ["vegetarian"], "diet": ["balanced"]}
        with pytest.raises(ValidationError, match="Predicate input must be a dictionary with a single key"):
            MealPlanRequest.model_validate(data)
            
    def test_invalid_enum_value(self):
        """Testa que um valor de enum inválido (ex: para diet) levanta um erro de validação."""
        data = self.sample_request_data.copy()
        data["plan"]["accept"] = {"diet": ["nao-e-uma-dieta-real"]}
        with pytest.raises(ValidationError):
            # A mensagem de erro exata pode variar, então apenas verificamos se uma ValidationError ocorre
            MealPlanRequest.model_validate(data)

    def test_extra_field_forbidden(self):
        """Testa que um campo extra no pedido levanta um erro devido a extra='forbid'."""
        data = self.sample_request_data.copy()
        data["campo_inesperado"] = "um_valor"
        with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
            MealPlanRequest.model_validate(data)

if __name__ == '__main__':
    # Isto permite executar os testes diretamente com `python test_meal_plan_models.py`
    unittest.main()
     