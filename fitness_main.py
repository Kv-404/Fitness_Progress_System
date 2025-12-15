import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from fitness_user import FitnessUser
from fitness_utils import bmi_category


print("\n===== FITNESS TRACKING SYSTEM =====\n")

# Ask only once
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
    print("4. View Workout Logs")
    print("5. Start New Day")
    print("6. Exit")

    choice = input("Enter choice (1-6): ")

    # Add Workout
    if choice == "1":
        workout = input("Workout type: ")
        duration = int(input("Duration (minutes): "))
        calories = int(input("Calories burned: "))
        user.add_workout(workout, duration, calories)
        print("Workout added")

    # Check BMI (no weight input)
    elif choice == "2":
        bmi = user.get_bmi()
        print("Current Weight:", user.current_weight, "kg")
        print("BMI:", bmi)
        print("Category:", bmi_category(bmi))

    # Generate Graphs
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
                plt.xlabel("Day")
                plt.ylabel("Calories")
                plt.title("Calories Moving Average")
                plt.savefig("weekly_progress.png")

        plt.show()
        print("Charts generated")

    # View Workout Logs 
    elif choice == "4":
        workouts = pd.read_csv("workouts.csv")
        if workouts.empty:
            print("⚠ No workout logs found.")
        else:
            print("\ALL WORKOUT LOGS:\n")
            print(workouts.to_string(index=False))

    # Start New Day
    elif choice == "5":
        new_weight = float(input("Enter today's weight (kg): "))
        user.start_new_day(new_weight)
        print(f"Day {user.current_day} started")

    # Exit
    elif choice == "6":
        print("Exiting… Stay Fit!")
        break

    else:
        print("Invalid choice")
