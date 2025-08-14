from enum import Enum

class UserSex(str,Enum):
    MALE = "male"
    FEMALE = "female"

class EnumsCaseInsensitive(str,Enum):

    @classmethod
    def _missing_(cls,value):
        if isinstance(value,str):

            for member in cls:
                if value.lower() == member.value.lower():
                    return member
        return None
class UserActivity(int, Enum):
    SEDENTARY = 1
    LIGHT_EXERCISE = 2
    MODERATE_EXERCISE = 3
    HEAVY_EXERCISE = 4
    ATHLETE = 5

class UserEthnicity(str, Enum):
    AFRICAN_CARIBBEAN = "African Caribbean"
    BLACK_AFRICAN = "Black African"
    CHINESE = "Chinese"
    JAPONESE = "Japonese"
    MIDDLE_EASTERN = "Middle Eastern"
    MIXED_FAMILY_ORIGIN = "Mixed family origin"
    SOUTH_ASIAN = "South Asian"
    WHITE_EUROPEAN = "White European"

class UserObjective(str, Enum):
    WEIGHT_LOSS = "Weight Loss"
    WEIGHT_GAIN = "Weight Gain"
    MAINTENANCE = "Maintenance"

class FoodTypeFatSecret(str, Enum):
    BRANDED = "Brand"
    GENERIC = "Generic"

class FoodImageFatSecret(str,Enum):
    STANDARD = "Standard"
    ISOLATED = "Isolated"

class ValuesFatSecret(str, Enum):
    TRUE = "1"
    FALSE = "0"
    UNKNOWN = "-1"

class DefaultFatSecret(str,Enum):
    YES = "1"
    NO = "0"

class RatingFatSecret(str,Enum):
    ONE = "1"
    TWO = "2"
    THREE = "3"
    FOUR = "4"
    FIVE = "5"
    NOT_RATED = "Not Rated"
class DietLabel(EnumsCaseInsensitive):
    BALANCED = "balanced"
    HIGH_PROTEIN = "high-protein"
    HIGH_FIBER = "high-fiber"
    LOW_CARB = "low-carb"
    LOW_FAT = "low-fat"
    LOW_SODIUM = "low-sodium"

#Enums for the real application---------------------------------------

class MealTypes(EnumsCaseInsensitive):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"


class TrainingTypes(EnumsCaseInsensitive):
    STRENGTH = "strength"
    EXPLOSIVE = "explosive"
    ENDURANCE = "endurance"
    NO_TRAINING = "no_training"

class SourceTypes(EnumsCaseInsensitive):
    EDAMAM = "edamam"
    FAT_SECRET = "fat_secret"
    GENERIC = "generic"
    USER_ADDED = "user_added"

#------------------------------------------------------


class CautionLabel(EnumsCaseInsensitive):
    GLUTEN = "gluten"
    WHEAT = "wheat"
    EGGS = "eggs"
    MILK = "milk"
    PEANUTS = "peanuts"
    TREE_NUTS = "tree-nuts"
    SOY = "soy"
    FISH = "fish"
    SHELLFISH = "shellfish"
    SULFITES = "sulfites"
    FODMAP = "fodmap"

class Allergens(EnumsCaseInsensitive):
    EGG = "Egg"
    FISH = "Fish"
    GLUTEN = "Gluten"
    LACTOSE = "Lactose"
    MILK = "Milk"
    NUTS = "Nuts"
    PEANUTS = "Peanuts"
    SESAME = "Sesame"
    SHELLFISH = "Shellfish"
    SOY = "Soy"

class FoodPreferences(EnumsCaseInsensitive):
    VEGAN = "Vegan"
    VEGETARIAN = "Vegetarian"

class ImageType(EnumsCaseInsensitive):
    ISOLATED = "2"
    STANDARD = "1"

class CuisineType(EnumsCaseInsensitive):
    AMERICAN = "american"
    ASIAN = "asian"
    BRITISH = "british"
    CARIBBEAN = "caribbean"
    CENTRAL_EUROPEAN = "central europe"
    CHINESE = "chinese"
    EASTERN_EUROPEAN = "eastern europe"
    FRENCH = "french"
    GREEK = "greek"
    INDIAN = "indian"
    ITALIAN = "italian"
    JAPANESE = "japanese"
    KOREAN = "korean"
    KOSHER = "kosher"
    MEDITERRANEAN = "mediterranean"
    MEXICAN = "mexican"
    MIDDLE_EASTERN = "middle eastern"
    NORDIC = "nordic"
    SOUTH_AMERICAN = "south american"
    SOUTH_EAST_ASIAN = "south east asian"
    WORLD = "world"

class DishType(EnumsCaseInsensitive):
    ALCOHOL_COCKTAIL = "alcohol cocktail"
    BISCUITS_AND_COOKIES = "biscuits and cookies"
    BREAD = "bread"
    CEREAL = "cereals"
    CONDIMENTS_AND_SAUCES = "condiments and sauces"
    DESSERTS = "desserts"
    DRINKS = "drinks"
    EGGS = "egg"
    ICE_CREAM_AND_CUSTARD = "ice cream and custard"
    MAIN_COURSE = "main course"
    PANCAKES = "pancake"
    PASTA = "pasta"
    PASTRY = "pastry"
    PIES_AND_TARTS = "pies and tarts"
    PIZZA = "pizza"
    PREPS = "preps"
    PRESERVE = "preserve"
    SALAD = "salad"
    SANDWICHES = "sandwiches"
    SEAFOOD = "seafood"
    SIDE_DISHES = "side dish"
    SOUPS = "soup"
    SPECIAL_OCCASIONS = "special occasions"
    STARTER = "starter"
    SWEETS = "sweets"

class MealType(EnumsCaseInsensitive):
    BREAKFAST = "breakfast"
    BRUNCH = "brunch"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"
    TEATIME = "teatime"
    STARTER = "starter"
    MAIN = "main"
    DESSERT = "dessert"

class ImageSizes(EnumsCaseInsensitive):
    THUMBNAIL = "Thumbnail"
    SMALL = "Small"
    LARGE = "Large"
    REGULAR = "Regular"


class HealthLabel(EnumsCaseInsensitive):
    FAT_FREE = "fat-free"
    LOW_FAT_ABS = "low-fat-abs"
    SUGAR_CONSCIOUS = "sugar-conscious"
    LOW_SUGAR = "low-sugar"
    LOW_POTASSIUM = "low-potassium"
    KIDNEY_FRIENDLY = "kidney-friendly"
    KETO_FRIENDLY = "keto-friendly"
    PLANT_BASED = "plant-based"
    VEGAN = "vegan"
    VEGETARIAN = "vegetarian"
    PESCATARIAN = "pescatarian"
    PALEO = "paleo"
    SPECIFIC_CARBS = "specific-carbs"
    MEDITERRANEAN = "Mediterranean"
    DASH = "DASH"
    DAIRY_FREE = "dairy-free"
    GLUTEN_FREE = "gluten-free"
    WHEAT_FREE = "wheat-free"
    EGG_FREE = "egg-free"
    MILK_FREE = "milk-free"
    PEANUT_FREE = "peanut-free"
    TREE_NUT_FREE = "tree-nut-free"
    SOY_FREE = "soy-free"
    FISH_FREE = "fish-free"
    SHELLFISH_FREE = "shellfish-free"
    PORK_FREE = "pork-free"
    RED_MEAT_FREE = "red-meat-free"
    CRUSTACEAN_FREE = "crustacean-free"
    CELERY_FREE = "celery-free"
    MUSTARD_FREE = "mustard-free"
    SESAME_FREE = "sesame-free"
    LUPINE_FREE = "lupine-free"
    MOLLUSK_FREE = "mollusk-free"
    ALCOHOL_FREE = "alcohol-free"
    NO_OIL_ADDED = "No-oil-added"
    SULFITE_FREE = "sulfite-free"
    FODMAP_FREE = "fodmap-free"
    KOSHER = "kosher"
    ALCOHOL_COCKTAIL = "alcohol-cocktail"
    IMMUNO_SUPPORTIVE = "immuno-supportive"

class MetricServingUnit(EnumsCaseInsensitive):
    GRAMS = "g"
    MILLILITERS = "ml"
    OZ = "oz"
    KILOGRAMS = "kg"
    CUP = "cup"
    TABLESPOON = "tbsp"
    TEASPOON = "tsp"
class NutrientTag(EnumsCaseInsensitive):
    ADDED_SUGAR = "SUGAR.added"
    CALCIUM = "CA"
    CARBOHYDRATE_NET = "CHOCDF.net"
    CARBOHYDRATE_DIFF = "CHOCDFF"
    CHOLESTROL = "CHOLE"
    ENERGY = "ENERC_KCAL"
    FAMS = "FAMS"
    FAPU = "FAPU"
    FASAT = "FASAT"
    FATRN = "FATRN"
    FIBTG = "FIBTG"
    FOLDFE = "FOLDFE"
    FOLFD = "FOLFD"
    FOLAC = "FOLAC"
    FE = "FE"
    MG = "MG"
    NIA = "NIA"
    PHOSPHORUS = "P"
    POTASSIUM = "K"
    PROCNT = "PROCNT"
    RIBF = "RIBF"
    NA = "NA"
    SUGAR_ALCOHOL = "Sugar.alcohol"
    SUGAR = "SUGAR"
    THIA = "THIA"
    FAT = "FAT"
    VITA_RAE = "VITA_RAE"
    VITB12 = "VITB12"
    VITB6A = "VITB6A"
    VITC = "VITC"
    VITD = "VITD"
    TOCPHA = "TOCPHA"
    VITK1 = "VITK1"
    WATER = "WATER"
    ZN = "ZN"

class ResponseStatusEdamam(str, Enum):
    OK = "ok"