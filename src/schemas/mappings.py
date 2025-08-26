from ..schemas.enums import CuisineType, UserActivity, UserActivityEdamam

# Mapping of countries to their associated cuisines
CountryCuisineMap = {
    "United States": CuisineType.AMERICAN,
    "Canada": CuisineType.AMERICAN,
    "United Kingdom": CuisineType.BRITISH,
    "England": CuisineType.BRITISH,
    "Scotland": CuisineType.BRITISH,
    "Wales": CuisineType.BRITISH,
    "France": CuisineType.FRENCH,
    "Italy": CuisineType.ITALIAN,
    "Greece": CuisineType.GREEK,
    "China": CuisineType.CHINESE,
    "Japan": CuisineType.JAPANESE,
    "Korea": CuisineType.KOREAN,
    "South Korea": CuisineType.KOREAN,
    "India": CuisineType.INDIAN,
    "Mexico": CuisineType.MEXICAN,
    "Spain": CuisineType.MEDITERRANEAN,
    "Portugal": CuisineType.MEDITERRANEAN,
    "Turkey": CuisineType.MEDITERRANEAN,
    "Brazil": CuisineType.SOUTH_AMERICAN,
    "Argentina": CuisineType.SOUTH_AMERICAN,
    "Colombia": CuisineType.SOUTH_AMERICAN,
    "Peru": CuisineType.SOUTH_AMERICAN,
    "Chile": CuisineType.SOUTH_AMERICAN,
    "Thailand": CuisineType.SOUTH_EAST_ASIAN,
    "Vietnam": CuisineType.SOUTH_EAST_ASIAN,
    "Malaysia": CuisineType.SOUTH_EAST_ASIAN,
    "Singapore": CuisineType.SOUTH_EAST_ASIAN,
    "Indonesia": CuisineType.SOUTH_EAST_ASIAN,
    "Philippines": CuisineType.SOUTH_EAST_ASIAN,
    "Jamaica": CuisineType.CARIBBEAN,
    "Cuba": CuisineType.CARIBBEAN,
    "Puerto Rico": CuisineType.CARIBBEAN,
    "Germany": CuisineType.CENTRAL_EUROPEAN,
    "Austria": CuisineType.CENTRAL_EUROPEAN,
    "Switzerland": CuisineType.CENTRAL_EUROPEAN,
    "Czech Republic": CuisineType.CENTRAL_EUROPEAN,
    "Poland": CuisineType.EASTERN_EUROPEAN,
    "Russia": CuisineType.EASTERN_EUROPEAN,
    "Ukraine": CuisineType.EASTERN_EUROPEAN,
    "Hungary": CuisineType.EASTERN_EUROPEAN,
    "Lebanon": CuisineType.MIDDLE_EASTERN,
    "Israel": CuisineType.MIDDLE_EASTERN,
    "Iran": CuisineType.MIDDLE_EASTERN,
    "Saudi Arabia": CuisineType.MIDDLE_EASTERN,
    "UAE": CuisineType.MIDDLE_EASTERN,
    "Norway": CuisineType.NORDIC,
    "Sweden": CuisineType.NORDIC,
    "Denmark": CuisineType.NORDIC,
    "Finland": CuisineType.NORDIC,
    "Iceland": CuisineType.NORDIC,
}

EthnicityCuisineMap = {
    "African Caribbean": CuisineType.CARIBBEAN,
    "Black African": CuisineType.WORLD,  # Using WORLD as a general category
    "Chinese": CuisineType.CHINESE,
    "Japanese": CuisineType.JAPANESE,
    "Middle Eastern": CuisineType.MIDDLE_EASTERN,
    "South Asian": CuisineType.INDIAN,
    "White European": CuisineType.MEDITERRANEAN,  # Default to Mediterranean for European
}

UserActivityMap = {
        UserActivity.SEDENTARY: 1.2,
        UserActivity.LIGHT_EXERCISE: 1.375,
        UserActivity.MODERATE_EXERCISE: 1.55,
        UserActivity.HEAVY_EXERCISE: 1.725,
        UserActivity.ATHLETE: 1.9
    }

UserActivityEdamamMap = {
    UserActivity.SEDENTARY: UserActivityEdamam.SEDENTARY,
    UserActivity.LIGHT_EXERCISE: UserActivityEdamam.SEDENTARY,
    UserActivity.MODERATE_EXERCISE: UserActivityEdamam.MODERATELY_ACTIVE,
    UserActivity.HEAVY_EXERCISE: UserActivityEdamam.VIGOROUSLY_ACTIVE,
    UserActivity.ATHLETE: UserActivityEdamam.EXTREMELY_ACTIVE
}