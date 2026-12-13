
from helpers import load_csv

restaurants = load_csv("restaurants.csv")
menu_items = load_csv("menu_items.csv")
orders = load_csv("orders.csv")
order_items = load_csv("order_items.csv")
customers = load_csv("customers.csv")
couriers = load_csv("couriers.csv")

# 1.3. Cleaning decisions
# ----------------------------------------------------------------------------------------------------------------------
print()

# a.
# Remove the row with customer_id = 24 from the 'customers' table.
# The 'city' field is empty, and the row is a test recorded

# b.
# Remove the extra copies of the following identical rows:
#   courier_id = 3 in 'couriers'
#   item_id = 305 in 'menu_items',
#   order_id: 20031 in 'orders',
#   order_item_id: 91 in 'order_items'
# Keep the first copy of each row because the copies contain exactly the same information.

# c.
# Keep the first customer record for each email address.
#   In 'customers', customer_id = 5 and customer_id = 23 share an email address.
#   Keep customer_id = 5 because it appears first, and remove customer_id = 23.

# d.
# Remove test customer records because they are not real customers.
# The test record (customer_id = 24) will be removed in step (a) because its city field is empty.
# If this record passed the empty-field check, I would exclude it by its
# known test email address (test@test.com).

# e.
# Standardize city names in the 'customers' table.
# Trim leading and trailing spaces and use consistent capitalization
# so that different versions of the same city are grouped together.

# f.
# Replace invalid dates with empty fields because the correct dates are unknown.
# This applies to the registration_date of customer_id = 12 and the order_date of order_id = 20063.

# g.
# Remove menu items with a price of zero or less.
#    The correct prices are unknown, so these records cannot be corrected.
#    In 'menu_items', item_id = 337 has a price of 0.

# h.
# Change the commission rate for Burger House (restaurant_id = 4) from 15 to 0.15.
#    In this column, 1.5 means 150% and 15 means 1500%. Both rates
#    would make the commission greater than the full order value.
#    The other rates range from 10% to 18%, so assume the intended rate was 15% and store it as 0.15.

# i.
# Standardize cuisine names in the 'restaurants' table.
# Trim leading and trailing spaces and use consistent capitalization
# so that different versions of the same cuisine are grouped together.


# j, k, l, m
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Print the column names for each table to see which tables share ID columns.
# This helps identify where to check for related rows in steps j–m.

tables = {
    "restaurants": restaurants,
    "menu_items": menu_items,
    "orders": orders,
    "order_items": order_items,
    "customers": customers,
    "couriers": couriers,
}

for table_name, rows in tables.items():
    if rows:
        columns = list(rows[0].keys())
        print(f"{table_name}: {columns}")
    else:
        print(f"{table_name}: no data rows")


# ======================================================================================
print("\nRESTAURANT_ID = 99"
      "\n============================================================================="
      )
# ======================================================================================

# j - The no_existing_restaurants() function found a menu item that
#     references restaurant_id = 99, which does not exist in 'restaurants'.
#     Check 'menu_items' for all dishes that reference restaurant 99
#     to identify which rows need to be excluded.

found = False
for item in menu_items:
    if item["restaurant_id"] == "99":
        found = True
        print(f"Restaurant ID '{item["restaurant_id"]}' found in 'menu_items' => {item}")

if not found:
    print("No menu items reference restaurant_id = 99.")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Menu item 338 references restaurant_id = 99 and will be excluded.
# Check 'order_items' for rows with item_id = 338. Any matching rows
# must also be excluded because they reference the removed menu item.

found = False
for item in order_items:
    if item["item_id"] == "338":
        found = True
        print(f"{item['item_id']}:{item}")

if not found:
    print("No item_id = 338 in order_items")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# The 'orders' table also has a 'restaurant_id' column.
# Check whether any orders reference restaurant_id = 99.
# If any do, exclude those orders and their associated order items.

found = False
for order in orders:
    if order["restaurant_id"] == "99":
        found = True
        print(f"Restauran ID '{order["restaurant_id"]}' found in 'orders' => {order}")

if not found:
    print("'Orders' table doesn't have restaurant_id = 99.")


# Conclusion - j:
# Exclude menu item 338 because restaurant_id = 99 does not exist
#    in 'restaurants' and the correct restaurant is unknown.

#    No order items reference item 338, and no orders reference
#    restaurant 99, so this issue requires no further removals.

# ======================================================================================
print("\nCUSTOMER_ID = 999"
      "\n=============================================================================")
# ======================================================================================

# k - Customer 999 does not exist in 'customers'.
#     Check 'orders' for all rows with customer_id = 999
#     to identify which orders need to be excluded.

found = False
for order in orders:
    if order["customer_id"] == "999":
        found = True
        print(f"Customer ID '{order['customer_id']}' found in 'orders' => {order}")

if not found:
    print("'Orders' table doesn't have customer_id = 999.")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Order 20061 references the missing customer and will be excluded.
# Check 'order_items' for all rows with order_id = 20061.
# Exclude any matching rows because they belong to the removed order.

found = False
for item in order_items:
    if item["order_id"] == "20061":
        found = True
        print(f"Order ID '{item['order_id']}' found in 'order_items' => {order}")

if not found:
    print("No order items belong to order 20061.")


# Conclusion - k:
# Exclude order 20061 from the cleaned 'orders' list because
#    customer_id = 999 does not exist in 'customers'.
#    Also exclude order items 123 and 124 from the cleaned
#    'order_items' list because both belong to order 20061.


# ======================================================================================
print("\nCOURIER_ID = 77"
      "\n=============================================================================")
# ======================================================================================

# l - Courier 77 does not exist in 'couriers'.
#     Check 'orders' for all rows with courier_id = 77
#     to identify which orders need to be excluded.


found = False
for order in orders:
    if order["courier_id"] == "77":
        found = True
        print(f"Courier ID '{order['courier_id']}' found in 'orders' => {order}")

if not found:
    print("'Orders' table doesn't have courier_id = 77")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Order 20062 references the missing courier and will be excluded.
# Check 'order_items' for rows with order_id = 20062.
# Exclude any matching rows because they belong to the removed order.

found = False
for order in order_items:
    if order["order_id"] == "20062":
        found = True
        print(f"Order ID '{order['order_id']}' found in 'order_items'  => {order}")

if not found:
    print(f"'Order items' table doesn't have order_id = 20062.")


# Conclusion - l:
# Exclude order 20062 from the cleaned 'orders' list because
# courier_id = 77 does not exist in 'couriers'.
# Also exclude order items 125 and 126 from the cleaned
# 'order_items' list because both belong to order 20062.


# ======================================================================================
print("\nITEM_ID = 999"
      "\n=============================================================================")
# ======================================================================================

# m - Menu item 999 does not exist in 'menu_items'.
#     Check 'order_items' for all rows with item_id = 999
#     to identify which order items need to be excluded.


found = False
for item in order_items:
    if item["item_id"] == "999":
        found = True
        print(f"Item ID '{item["item_id"]}' found in 'order_items' => {item}")

if not found:
    print("No order items reference item_id = 999.")


# Conclusion - m:
# Exclude order item 134 from the cleaned 'order_items' list
# because it references item_id = 999 and the correct dish is unknown.
# No other table references this order_item_id, so no additional
# rows need to be removed for this issue.

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~



# n.
# Replace negative delivery times with empty fields because
#    the actual delivery duration is unknown.
#    In 'orders', order_id = 20064 has delivery_minutes = -20.
#    Keep the order and exclude it from delivery time calculations.

# o.
# Replace ratings outside the range of 1 to 5 with empty fields.
#    In 'orders', order_id = 20065 has a rating of 7.
#    The correct rating is unknown, and an empty rating is allowed, so keep the order and clear only its rating.

# p.
# Remove order items with a quantity of zero or less.
#    A valid quantity must be positive, and the actual quantities are unknown.
#    In 'order_items', order_item_id = 136 has a quantity of 0,
#    and order_item_id = 137 has a quantity of -2.

# q.
# Remove order items whose menu item belongs to a different restaurant
#    than the one listed on the order. The intended menu item is unknown.
#    Order item 133: order restaurant = 8, menu item restaurant = 2.
#    Order item 135: order restaurant = 4, menu item restaurant = 5.


