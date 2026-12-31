import json
from pathlib import Path

restaurants = [
    {"id": "REST001", "name": "Bhavana Food Court", "city": "Hyderabad"},
    {"id": "REST002", "name": "Spice Garden", "city": "Bengaluru"}
]

ingredients = [
    {"id": "ING001", "restaurant_id": "REST001", "name": "Rice", "unit": "kg", "price_per_unit_inr": 60},
    {"id": "ING002", "restaurant_id": "REST001", "name": "Chicken", "unit": "kg", "price_per_unit_inr": 240},
    {"id": "ING003", "restaurant_id": "REST001", "name": "Cooking Oil", "unit": "litre", "price_per_unit_inr": 150},
    {"id": "ING004", "restaurant_id": "REST002", "name": "Tomatoes", "unit": "kg", "price_per_unit_inr": 40}
]

recipes = [
    {"id": "REC001", "restaurant_id": "REST001", "name": "Chicken Biryani", "selling_price_inr": 180},
    {"id": "REC002", "restaurant_id": "REST002", "name": "Tomato Rice", "selling_price_inr": 100}
]

recipe_ingredients = [
    {"id": "RI001", "recipe_id": "REC001", "ingredient_id": "ING001", "quantity_used": 0.25, "unit": "kg"},
    {"id": "RI002", "recipe_id": "REC001", "ingredient_id": "ING002", "quantity_used": 0.20, "unit": "kg"},
    {"id": "RI003", "recipe_id": "REC001", "ingredient_id": "ING003", "quantity_used": 0.03, "unit": "litre"},
    {"id": "RI004", "recipe_id": "REC002", "ingredient_id": "ING004", "quantity_used": 0.15, "unit": "kg"}
]

daily_sales = [
    {"id": "SALE001", "restaurant_id": "REST001", "recipe_id": "REC001", "sale_date": "2026-12-30", "quantity_sold": 25, "total_revenue_inr": 4500},
    {"id": "SALE002", "restaurant_id": "REST002", "recipe_id": "REC002", "sale_date": "2026-12-30", "quantity_sold": 15, "total_revenue_inr": 1500}
]

wastage_records = [
    {"id": "WST001", "restaurant_id": "REST001", "ingredient_id": "ING001", "wastage_date": "2026-12-30", "quantity_wasted": 2, "unit": "kg", "wastage_cost_inr": 120, "reason": "Overcooking"},
    {"id": "WST002", "restaurant_id": "REST002", "ingredient_id": "ING004", "wastage_date": "2026-12-30", "quantity_wasted": 1, "unit": "kg", "wastage_cost_inr": 40, "reason": "Spoilage"}
]

data = {
    "restaurants": restaurants,
    "ingredients": ingredients,
    "recipes": recipes,
    "recipe_ingredients": recipe_ingredients,
    "daily_sales": daily_sales,
    "wastage_records": wastage_records
}

output_path = Path(__file__).resolve().parents[1] / "data" / "restaurant_sample.json"
output_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

print("Synthetic restaurant data generated successfully!")
print(f"Saved to: {output_path}")