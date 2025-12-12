from input_validation import (get_non_empty_string,
                                                            get_positive_integer,
                                                            get_non_negative_integer)

exercise_data = { }  # Stores duration and calories of exercise

def insert_exercise(exercise):
    exercise_data[exercise] = {'duration': 0 , 'calories': 0 }

def update_exercise(exercise, duration, calories):
    exercise_data[exercise]['duration'] += duration
    exercise_data[exercise]['calories'] += calories

def calculate_totals():
    total_duration =  0
    total_calories = 0

    for exercise, data in exercise_data.items():
        total_duration += data['duration']
        total_calories += data['calories']

    return total_duration, total_calories


def show_summary():
    print("\n Summary")

    for exercise, data in exercise_data.items():
        print(f"{exercise.capitalize()}: {data['duration']} minutes,"
              f"  {data['calories']} calories\n")

    total_duration, total_calories = calculate_totals()

    print(f"Total duration of all exercises: {total_duration} minutes")
    print(f"Total calories burned during exercises: {total_calories} calories\n")

def log_exercise():
    exercise = get_non_empty_string("Enter the type of exercise"
                                    " (e.g , running, cycling ):")
    duration = get_positive_integer("Enter the duration in minutes:")
    calories = get_non_negative_integer("Enter the calories burned:")

    if exercise not in exercise_data:
        insert_exercise(exercise)

    update_exercise(exercise, duration, calories)

    print(f"Name of exercise logged: {exercise.capitalize()}\n"
          f" Duration: {duration} minutes\n "
          f" Number of calories burned: {calories} calories. \n"
          )