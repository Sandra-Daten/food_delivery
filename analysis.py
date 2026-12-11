# ======================================================================================================================
#   PART 3 - PYTHON: DATA QUALITY CHECKS & CLEANING
# ======================================================================================================================

from helpers import load_clean_csv

couriers_clean = load_clean_csv("couriers_clean.csv")
customers_clean = load_clean_csv("customers_clean.csv")
menu_items_clean = load_clean_csv("menu_items_clean.csv")
order_items_clean = load_clean_csv("order_items_clean.csv")
orders_clean = load_clean_csv("orders_clean.csv")
restaurants_clean = load_clean_csv("restaurants_clean.csv")


# ---------------------------------------------------------------------
# 3.1. Print the following:
#      Total number of orders
#      Total number of order items
#      Total revenue from delivery fees (sum delivery_fee from orders)
#      (This total must match the result of SQL query 18)


total_orders_clean = len(orders_clean)
print(f"\nTotal number of orders_clean: {total_orders_clean}")

total_order_items_clean = len(order_items_clean)
print(f"\nTotal number of order_items_clean: {total_order_items_clean}")

total_delivery_revenue = 0
for order in orders_clean:
    delivery_fee = int(order["delivery_fee"])
    total_delivery_revenue += delivery_fee

print(f"\nTotal revenue from delivery fees: {total_delivery_revenue}")

# ---------------------------------------------------------------------
# 3.2. Calculate the total value of all food ordered.
#      Multiply the unit price by the quantity for each order item
#      and add up the results.
#      Hint: Create a dictionary that maps item_id to price, then loop
#      through the order items.
#      Compare your result with the sum of the order totals from SQL query 10.


# This function is used in steps 3.2. and 3.4.
def calculate_item_value(order_item, price_by_item_id):
    item_id = order_item["item_id"]
    price = price_by_item_id[item_id]
    quantity = int(order_item["quantity"])

    return price * quantity


price_by_item_id = {}

for menu_item in menu_items_clean:
    item_id = menu_item["item_id"]
    price_by_item_id[item_id] = int(menu_item["price"])

# print(price_by_item_id)

total_food_value = 0

for order_item in order_items_clean:
    item_total = calculate_item_value(order_item, price_by_item_id)

    total_food_value += item_total

print(f"\nTotal food value: {total_food_value}")


# ---------------------------------------------------------------------
# 3.3. Count deliveries per courier using a dictionary that maps
#      courier_id to the number of deliveries.
#
#      Hint:
#          counts = {}
#          for order in orders:
#              courier = order["courier_id"]
#              if courier in counts:
#                  counts[courier] += 1
#              else:
#                  counts[courier] = 1
#
#      Print the courier with the most deliveries.
#      Compare your result with SQL query 7.


counts = {}

for order in orders_clean:
    courier = order["courier_id"]

    if courier in counts:
        counts[courier] += 1
    else:
        counts[courier] = 1

print(f"\nNumber of deliveries per courier: {counts}")


# The courier with the most deliveries:

def find_highest_value(values_by_id):
    top_key = None
    top_value = None

    for key, value in values_by_id.items():
        if top_value is None or value > top_value:
            top_key = key
            top_value = value

    return top_key, top_value


top_courier_id, most_deliveries = find_highest_value(counts)

print(f"Courier ID {top_courier_id} made the most deliveries: {most_deliveries}")
# The result matches SQL query 7: courier 6 made the most deliveries (12).


# ---------------------------------------------------------------------
# 3.4. Calculate total food sales per restaurant using a dictionary
#      that maps each restaurant_id to its total sales.

#      Print the name of the restaurant with the highest food sales.
#      Compare your result with SQL query 16.


restaurant_by_order_id = {}

for order in orders_clean:
    order_id = order["order_id"]
    restaurant_by_order_id[order_id] = order["restaurant_id"]

# print(restaurant_by_order_id)

food_sales_by_restaurant = {}

for order_item in order_items_clean:
    order_id = order_item["order_id"]
    restaurant_id = restaurant_by_order_id[order_id]
    item_total = calculate_item_value(order_item, price_by_item_id)

    if restaurant_id in food_sales_by_restaurant:
        food_sales_by_restaurant[restaurant_id] += item_total
    else:
        food_sales_by_restaurant[restaurant_id] = item_total

print("Food sales by restaurant:", food_sales_by_restaurant)

# Finding the restaurant with the highest food sale
top_restaurant_id, highest_food_sale = (
    find_highest_value(food_sales_by_restaurant)
)

# Print the restaurant name with the highest food sale
for restaurant in restaurants_clean:
    if restaurant["restaurant_id"] == top_restaurant_id:
        restaurant_name = restaurant["name"]
        print(f"{restaurant_name}, (with ID {top_restaurant_id}), had the highest food sales: {highest_food_sale:.2f}")
        break
# The results match SQL query 16


# ---------------------------------------------------------------------
# 3.5. Calculate the average order rating. Skip unrated orders.
#      Hint: Sum the ratings that are not empty strings ("") and divide
#      by the number of rated orders, not the total number of orders.

rating_values = []

for order in orders_clean:
    rating = order["rating"]

    if rating != "":
        rating_values.append(int(rating))

count = len(rating_values)

if count > 0:
    avg_rating = sum(rating_values) / count
else:
    avg_rating = None

# print("Ratings:", rating_values)
# print(f"Number of rated orders: {count}")
print(f"Average order rating: {avg_rating:.2f}")








