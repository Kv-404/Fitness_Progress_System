import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from fitness_user import FitnessUser
from fitness_utils import bmi_category


print("\n===== FITNESS TRACKING SYSTEM =====\n")

# ASK ONLY ONCE
name = input("Enter your name: ")
height = float(input("Enter your height (cm): "))
weight = float(input("Enter your current weight (kg): "))

user = FitnessUser(name, height, weight)

print("\nDay 1 started")

while True:
    print(f"\n--- DAY {user.current_day} ---")
    print("1. Add Workout")
    print("2. Check BMI")
    print("3. Generate Progress Charts")
    print("4. Start New Day")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    # ADD WORKOUT
    if choice == "1":
        workout = input("Workout type: ")
        duration = int(input("Duration (minutes): "))
        calories = int(input("Calories burned: "))
        user.add_workout(workout, duration, calories)
        print("Workout added")

    # BMI
    elif choice == "2":
        bmi = user.get_bmi()
        print("Current Weight:", user.current_weight, "kg")
        print("BMI:", bmi)
        print("Category:", bmi_category(bmi))

    # GRAPHS
    elif choice == "3":
        workouts = pd.read_csv("workouts.csv")
        weights = pd.read_csv("weights.csv")

        # Weight graph
        plt.figure()
        plt.plot(weights["Day"], weights["Weight"], marker="o")
        plt.xlabel("Day")
        plt.ylabel("Weight (kg)")
        plt.title("Weight Progress")
        plt.savefig("weight_trend.png")

        # Calories per day
        if not workouts.empty:
            daily_cal = workouts.groupby("Day")["Calories"].sum()

            plt.figure()
            plt.bar(daily_cal.index, daily_cal.values)
            plt.xlabel("Day")
            plt.ylabel("Calories Burned")
            plt.title("Calories Burned Per Day")
            plt.savefig("calories_bar.png")

            if len(daily_cal) >= 3:
                avg = np.convolve(
                    daily_cal.values,
                    np.ones(3) / 3,
                    mode="valid"
                )
                plt.figure()
                plt.plot(range(1, len(avg) + 1), avg)
                plt.title("Calories Moving Average")
                plt.xlabel("Day")
                plt.ylabel("Calories")
                plt.savefig("weekly_progress.png")

        plt.show()
        print("Charts generated")

    # NEW DAY
    elif choice == "4":
        new_weight = float(input("Enter today's weight (kg): "))
        user.start_new_day(new_weight)
        print(f"Day {user.current_day} started")

    # EXIT
    elif choice == "5":
        print("Exiting… Stay Fit!")
        break

    else:
        print("Invalid choice")
