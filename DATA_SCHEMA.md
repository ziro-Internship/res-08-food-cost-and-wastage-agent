# Synthetic Data Schema – RES-08 Food Cost & Wastage Agent

## 1. Restaurants

Stores restaurant information.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 1 | Primary key |
| name | text | Green Leaf Cafe | Restaurant name |
| city | text | Hyderabad | Restaurant location |

## 2. Ingredients

Stores ingredient details and purchase prices.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 101 | Primary key |
| restaurant_id | integer | 1 | References restaurants.id |
| name | text | Rice | Ingredient name |
| unit | text | kg | Measurement unit |
| price_per_unit_inr | decimal | 60.00 | Purchase price per unit |

## 3. Recipes

Stores food dish information.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 201 | Primary key |
| restaurant_id | integer | 1 | References restaurants.id |
| name | text | Veg Biryani | Dish name |
| selling_price_inr | decimal | 150.00 | Selling price per plate |

## 4. Recipe Ingredients

Stores ingredients and quantities used in each recipe.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 301 | Primary key |
| recipe_id | integer | 201 | References recipes.id |
| ingredient_id | integer | 101 | References ingredients.id |
| quantity_used | decimal | 0.20 | Quantity used per recipe |
| unit | text | kg | Measurement unit |

## 5. Daily Sales

Stores daily restaurant sales information.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 401 | Primary key |
| restaurant_id | integer | 1 | References restaurants.id |
| recipe_id | integer | 201 | References recipes.id |
| sale_date | date | 2026-12-24 | Date of sale |
| quantity_sold | integer | 25 | Number of plates sold |
| total_revenue_inr | decimal | 3750.00 | Total sales amount |

## 6. Wastage Records

Stores information about wasted food and ingredients.

| Field | Type | Sample value | Notes |
|---|---|---|---|
| id | integer | 501 | Primary key |
| restaurant_id | integer | 1 | References restaurants.id |
| ingredient_id | integer | 101 | References ingredients.id |
| wastage_date | date | 2026-12-24 | Date of wastage |
| quantity_wasted | decimal | 2.00 | Quantity wasted |
| unit | text | kg | Measurement unit |
| wastage_cost_inr | decimal | 120.00 | Estimated wastage cost |
| reason | text | Expired | Reason for wastage |

## Sample Rows

### Restaurants

| id | name | city |
|---|---|---|
| 1 | Green Leaf Cafe | Hyderabad |
| 2 | Spice Hub | Hyderabad |
| 3 | Food Corner | Vijayawada |

### Ingredients

| id | restaurant_id | name | unit | price_per_unit_inr |
|---|---|---|---|---|
| 101 | 1 | Rice | kg | 60.00 |
| 102 | 1 | Tomato | kg | 40.00 |
| 103 | 1 | Onion | kg | 35.00 |

### Recipes

| id | restaurant_id | name | selling_price_inr |
|---|---|---|---|
| 201 | 1 | Veg Biryani | 150.00 |
| 202 | 1 | Tomato Rice | 100.00 |
| 203 | 1 | Veg Pulao | 120.00 |

### Daily Sales

| id | restaurant_id | recipe_id | sale_date | quantity_sold | total_revenue_inr |
|---|---|---|---|---|---|
| 401 | 1 | 201 | 2026-12-24 | 25 | 3750.00 |
| 402 | 1 | 202 | 2026-12-24 | 15 | 1500.00 |
| 403 | 1 | 203 | 2026-12-24 | 10 | 1200.00 |

### Wastage Records

| id | restaurant_id | ingredient_id | wastage_date | quantity_wasted | unit | wastage_cost_inr | reason |
|---|---|---|---|---|---|---|---|
| 501 | 1 | 101 | 2026-12-24 | 2.00 | kg | 120.00 | Expired |
| 502 | 1 | 102 | 2026-12-24 | 1.00 | kg | 40.00 | Spoiled |
| 503 | 1 | 103 | 2026-12-24 | 0.50 | kg | 17.50 | Over-preparation |

## How Tables Connect

- ingredients.restaurant_id -> restaurants.id
- recipes.restaurant_id -> restaurants.id
- recipe_ingredients.recipe_id -> recipes.id
- recipe_ingredients.ingredient_id -> ingredients.id
- daily_sales.restaurant_id -> restaurants.id
- daily_sales.recipe_id -> recipes.id
- wastage_records.restaurant_id -> restaurants.id
- wastage_records.ingredient_id -> ingredients.id

## Data Design Notes

- All data is synthetic and created for testing.
- INR represents Indian Rupees.
- Decimal values are used for ingredient quantities and costs.
- Each restaurant can have multiple ingredients, recipes, sales records, and wastage records.
- Primary keys uniquely identify each record.
