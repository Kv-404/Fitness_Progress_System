def calorie_validator(func):
    def wrapper(*args, **kwargs):
        calories = args[-1]
        if calories <= 0:
            print("Calories must be greater than 0")
            return
        return func(*args, **kwargs)
    return wrapper


bmi_category = lambda bmi: (
    "Underweight" if bmi < 18.5 else
    "Normal" if bmi < 25 else
    "Overweight" if bmi < 30 else
    "Obese"
)
