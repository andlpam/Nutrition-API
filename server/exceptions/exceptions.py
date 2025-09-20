
class NoMealPlanFoundException(Exception):
    """
    Exception raised when no meal plan is found for a user.
    """
    def __init__(self, message: str = "No meal plan found for the user."):
        super().__init__(message)
