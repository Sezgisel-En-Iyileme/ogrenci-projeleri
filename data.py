
import csv

def load_meals(filename="meals.csv"):
    meals = []

    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            meal = {
                "meal_id": int(row["meal_id"]),
                "meal_name": row["meal_name"],
                "portion_g": float(row["portion_g"]),
                "calories_kcal": float(row["calories_kcal"]),
                "protein_g": float(row["protein_g"]),
                "cost_tl": float(row["cost_tl"])
            }

            meals.append(meal)

    return meals
