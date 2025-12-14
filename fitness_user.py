import pandas as pd
import os
from fitness_utils import calorie_validator


class FitnessUser:
    def __init__(self, name, height_cm, start_weight):
        self.name = name
        self.height_m = height_cm / 100
        self.current_day = 1
        self.current_weight = start_weight
        self.create_files()
        self.save_weight()

    def create_files(self):
        if not os.path.exists("workouts.csv"):
            pd.DataFrame(
                columns=["Day", "Workout", "Duration(min)", "Calories"]
            ).to_csv("workouts.csv", index=False)

        if not os.path.exists("weights.csv"):
            pd.DataFrame(
                columns=["Day", "Weight"]
            ).to_csv("weights.csv", index=False)

    def save_weight(self):
        pd.DataFrame([{
            "Day": self.current_day,
            "Weight": self.current_weight
        }]).to_csv("weights.csv", mode="a", header=False, index=False)

    @calorie_validator
    def add_workout(self, workout, duration, calories):
        pd.DataFrame([{
            "Day": self.current_day,
            "Workout": workout,
            "Duration(min)": duration,
            "Calories": calories
        }]).to_csv("workouts.csv", mode="a", header=False, index=False)

    def start_new_day(self, new_weight):
        self.current_day += 1
        self.current_weight = new_weight
        self.save_weight()

    def get_bmi(self):
        return round(self.current_weight / (self.height_m ** 2), 2)
