from helpers import load_csv, is_valid_date, save_csv


def find_empty_values(table_name, rows):
    print(f"Empty values in '{table_name}':", end="")
    found_empty = False

    for row in rows:

        empty_columns = []

        for column, value in row.items():
            if value == "" and column != "rating":
                empty_columns.append(column)

        if empty_columns:
            found_empty = True
            print(f" '{', '.join(empty_columns)}'")
            print(row)

    if not found_empty:
        print(" No empty value.")


def duplicated_data(table_name, rows):
    seen = []
    not_found_duplicates = True

    for row in rows:
        if row not in seen:
            seen.append(row)
        else:
            not_found_duplicates = False
            print(f"Duplicate row in '{table_name}': {row}")

    if not_found_duplicates:
        print(f"No duplicate rows in '{table_name}'.")


def same_email(table_name, rows):
    seen = {}
    double_email = False

    for row in rows:

        email = row["email"]

        if email not in seen:
            seen[email] = row
        else:
            double_email = True
            print(f"Duplicate email '{email}' in '{table_name}':")
            print(f"First occurrence: {seen[email]}")
            print(f"Duplicate row:    {row}")

    if not double_email:
        print(f"No duplicate emails in '{table_name}'.")


def test_customers(table_name, rows):

    for row in rows:

        first_name = row["first_name"].strip().lower()
        last_name = row["last_name"].strip().lower()


        if first_name == "test" or last_name == "test":
            print(f"Test customers in '{table_name}': {row}")


def unique_cities(table_name, rows):
    seen = []

    for row in rows:

        city = row["city"]

        if city not in seen:
            seen.append(city)

    print(f"Cities in '{table_name}': {seen}")


def invalid_dates(table_name, rows, date_column):

    for row in rows:

        date_text = row[date_column]

        if not is_valid_date(date_text):
            print(f"A row with an invalid date in '{table_name}': {row}")


def find_invalid_prices(table_name, rows):

    for row in rows:

        price = int(row['price'])

        if price <= 0:
            print(f"Invalid price in '{table_name}': {row}")


def invalid_commission(table_name, rows):

    for row in rows:

        commission = float(row["commission"])

        if commission < 0 or commission > 1:
            print(f"Invalid commission rate in '{table_name}': {row}")


def all_cuisine(table_name, rows):
    seen = []

    for row in rows:

        cuisine = row["cuisine"]

        if cuisine not in seen:
            seen.append(cuisine)

    print(f"Cuisine values in '{table_name}': {seen}")


def no_existing_restaurants(table_name, restaurants, menu_items):
    restaurant_ids = []

    for row in restaurants:
        restaurant_ids.append(row["restaurant_id"])

    for row in menu_items:
        restaurant_id = row["restaurant_id"]

        if restaurant_id not in restaurant_ids:
            print(f"Menu item references restaurant_id '{restaurant_id}', which does not exist in 'restaurants': {row}")


def no_existing_customers(table_name, customers, orders):
    customer_ids = []

    for row in customers:
        customer_ids.append(row["customer_id"])

    for row in orders:
        customer_id = row["customer_id"]

        if customer_id not in customer_ids:
            print(f"Order references customer_id '{customer_id}', which does not exist in 'customers': {row}")


def no_existing_couriers(table_name, couriers, orders):
    courier_ids = []

    for row in couriers:
        courier_ids.append(row["courier_id"])

    for row in orders:
        courier_id = row["courier_id"]

        if courier_id not in courier_ids:
            print(f"Order references courier_id '{courier_id}', which does not exist in 'couriers': {row}")


def no_existing_items(table_name, menu_items, order_items):
    item_ids = []

    for row in menu_items:
        item_ids.append(row["item_id"])

    for row in order_items:
        item_id = row["item_id"]

        if item_id not in item_ids:
            print(f"Order item references item_id '{item_id}', which does not exist in 'menu_items': {row}")


def negative_delivery_time(table_name, rows):

    for row in rows:
        delivery_minutes = int(row["delivery_minutes"])

        if delivery_minutes < 0:
            print(f"The table '{table_name}' contains negative delivery time: {delivery_minutes} -> {row}")


def invalid_rating(table_name, rows):

    for row in rows:

        rating = row["rating"]

        if rating == "":
            continue

        rating = int(rating)

        if rating < 1 or rating > 5:
            print(f"Invalid rating '{rating}' in '{table_name}': {row}")


def invalid_quantity(table_name, rows):

    for row in rows:

        quantity = int(row["quantity"])

        if quantity <= 0:
            print(f"Invalid quantity in '{table_name}': {row}")


def invalid_restaurant(orders, menu_items, order_items):

    order_restaurant = {}
    for row in orders:
        order_key = row["order_id"]
        restaurant_value = row["restaurant_id"]
        order_restaurant[order_key] = restaurant_value

    # print(order_restaurant)

    item_restaurant = {}
    for row in menu_items:
        item_key = row["item_id"]
        restaurant_value = row["restaurant_id"]
        item_restaurant[item_key] = restaurant_value

    # print(item_restaurant)

    for row in order_items:
        order_id = row["order_id"]
        item_id = row["item_id"]

        if order_id not in order_restaurant or item_id not in item_restaurant:
            continue

        restaurant_of_order = order_restaurant[order_id]
        restaurant_of_item = item_restaurant[item_id]

        if restaurant_of_order != restaurant_of_item:
            print(
                f"Order item refers to a menu item from a different restaurant: {row}\n"
                f"Order restaurant ID: {restaurant_of_order}\n"
                f"Menu item restaurant ID: {restaurant_of_item}"
            )


def show_clean_rows(table_name,rows, columns):
    print(f"\n// {table_name} table:")

    header_cells = []
    for column, label, width in columns:
        header_cells.append(f"{label:<{width}}")

    print(" | ".join(header_cells))

    for row in rows:
        cells = []
        for column, label, width in columns:
            cells.append(f"{row[column]:<{width}}")
        print(" | ".join(cells))


def remove_identical_row(rows):

    rows_clean = []

    for row in rows:
        if row not in rows_clean:
            rows_clean.append(row)

    return rows_clean


def standardized_city_names(rows):
    rows_clean = []

    for row in rows:
        clean_row = row.copy()
        clean_row["city"] = row["city"].strip().title()
        rows_clean.append(clean_row)

    return rows_clean


def replace_invalid_dates(rows, date_column):

    rows_clean = []

    for row in rows:
        clean_row = row.copy()

        if not is_valid_date(clean_row[date_column]):
            clean_row[date_column] = ""

        rows_clean.append(clean_row)

    return rows_clean


def main():
    # ======================================================================================================================
    #   PART 1 - PYTHON: DATA QUALITY CHECKS & CLEANING
    # ======================================================================================================================

    # 1.1. Load all 6 CSV files and print the row count for each table.
    # ----------------------------------------------------------------------------------------------------------------------

    restaurants = load_csv("restaurants.csv")
    print(f"Restaurants: {len(restaurants)} rows")

    menu_items = load_csv("menu_items.csv")
    print(f"Menu_items: {len(menu_items)} rows")

    orders = load_csv("orders.csv")
    print(f"Orders: {len(orders)} rows")

    order_items = load_csv("order_items.csv")
    print(f"Order_items: {len(order_items)} rows")

    customers = load_csv("customers.csv")
    print(f"Customers: {len(customers)} rows")

    couriers = load_csv("couriers.csv")
    print(f"Couriers: {len(couriers)} rows")

    # 1.2.a. Find empty values in all tables
    # ----------------------------------------------------------------------------------------------------------------------


    find_empty_values("restaurants", restaurants)
    find_empty_values("menu_items", menu_items)
    find_empty_values("orders", orders)
    find_empty_values("order_items", order_items)
    find_empty_values("customers", customers)
    find_empty_values("couriers", couriers)

    # 1.2.b. Find duplicate values in tables - couriers, menu_items, orders, order_items
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    duplicated_data("couriers", couriers)
    duplicated_data("menu_items", menu_items)
    duplicated_data("orders", orders)
    duplicated_data("order_items", order_items)
    duplicated_data("customers", customers)
    duplicated_data("restaurants", restaurants)

    # 1.2.c. Find customers who share the same email
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    same_email("customers", customers)

    # 1.2.d. Find 'test' customers
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    test_customers("customers", customers)

    # 1.2.e. Print all unique cities
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    unique_cities("customers", customers)
    unique_cities("restaurants", restaurants)

    # 1.2.f. Print invalid dates in "customers" and "orders"
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    invalid_dates("customers", customers, "registration_date")
    invalid_dates("orders", orders, "order_date")

    # 1.2.g. Print dishes with a price <= 0
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    find_invalid_prices("menu_items", menu_items)


    # 1.2.h. Print restaurants with an invalid commission rate
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    invalid_commission("restaurants", restaurants)

    # 1.2.i. Show invalid dates in "customers" and "orders"
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    all_cuisine("restaurants", restaurants)

    # 1.2.j. jela koja pripadaju restoranu koji ne postoji
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    no_existing_restaurants("menu_items", restaurants, menu_items)


    # 1.2.k. porudžbine kupaca koji ne postoje
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    no_existing_customers("orders", customers, orders)


    # 1.2.l. porudžbine kurira koji ne postoje
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    no_existing_couriers("orders", couriers, orders)


    # 1.2.m. stavke sa jelom koje ne postoji
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    no_existing_items("order_items", menu_items, order_items)

    # 1.2.n. negativno vreme dostave
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    negative_delivery_time("orders", orders)

    # 1.2.o. ocena koja nije između 1 i 5 (pazi na prazne!)
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    invalid_rating("orders", orders)

    # 1.2.p. stavke sa quantity <= 0
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    invalid_quantity("order_items", order_items)

    # 1.2.q. stavka u kojoj je poručeno jelo iz DRUGOG restorana,a ne iz restorana iz kog je porudžbina
    # ----------------------------------------------------------------------------------------------------------------------
    print()


    invalid_restaurant(orders, menu_items, order_items)

    # 1.3. Cleaning plan
    # ----------------------------------------------------------------------------------------------------------------------
    print()

    # See 'cleaning_plan.py' for the cleaning decisions and supporting checks.
    # The plan is in a separate file so it can be opened alongside this script
    # while implementing the cleaning steps in section 1.4.

    # 1.4. Cleaning
    # ----------------------------------------------------------------------------------------------------------------------
    print()

    # a. Keep the columns without empty values in the 'customers' table

    customers_clean = []

    for customer in customers:

        empty_columns = []

        for column, value in customer.items():
            if value == "" and column != "rating":
                empty_columns.append(column)
                print(empty_columns)

        if not empty_columns:
            customers_clean.append(customer)


    # print("// Clean_customers table:")
    # print(f"{'ID':<5} | {'First name':<15} | {'Last name':<15} | {'Email':<35} | {'City':<14} | Registration date")
    #
    # for customer in clean_customers:
    #     print(
    #         f"{customer['customer_id']:<5} | "
    #         f"{customer['first_name']:<15} | "
    #         f"{customer['last_name']:<15} | "
    #         f"{customer['email']:<35} | "
    #         f"{customer['city']:<15}| "
    #         f"{customer['registration_date']:<15}"
    #     )


    customer_columns = [
        ("customer_id", "ID", 5),
        ("first_name", "First name", 15),
        ("last_name", "Last name", 15),
        ("email", "Email", 35),
        ("city", "City", 15),
        ("registration_date", "Registration date", 17),
    ]


    show_clean_rows("Clean customers", customers_clean, customer_columns)

    # b. Remove identical rows from the tables 'couriers', 'menu_items', 'orders', 'order_items'


    couriers_clean = remove_identical_row(couriers)
    menu_items_clean = remove_identical_row(menu_items)
    orders_clean = remove_identical_row(orders)
    order_items_clean = remove_identical_row(order_items)

    # b - show 'couriers_clean'

    courier_columns = [
        ("courier_id", "ID", 5),
        ("first_name", "First name", 15),
        ("last_name", "Last name", 15),
        ("vehicle", "Vehicle", 35),
        ("hire_date", "Hire_date", 15)
    ]
    show_clean_rows("Clean couriers", couriers_clean, courier_columns)

    # b - show 'menu_items_clean'

    menu_items_columns = [
        ("item_id", "ID", 5),
        ("restaurant_id", "Restaurant ID", 15),
        ("item_name", "Item name", 25),
        ("category", "Category", 35),
        ("price", "Price", 15)
    ]
    show_clean_rows("Clean menu items", menu_items_clean, menu_items_columns)

    # b - show 'orders_clean'

    orders_columns = [
        ("order_id", "ID", 5),
        ("customer_id", "Customer ID", 15),
        ("restaurant_id", "Restaurant ID", 15),
        ("courier_id", "Courier ID", 15),
        ("order_date", "Order date", 15),
        ("delivery_fee", "Delivery fee", 15),
        ("delivery_minutes", "Delivery minutes", 15),
        ("rating", "Rating", 15)
    ]
    show_clean_rows("Clean orders", orders_clean, orders_columns)

    # b - show 'order_items_clean'

    order_items_columns = [
        ("order_item_id", "ID", 5),
        ("order_id", "Order ID", 15),
        ("item_id", "Item ID", 15),
        ("quantity", "Quantity", 35)
    ]
    show_clean_rows("Clean order items", order_items_clean, order_items_columns)

    # c - Keep the first customer record for each email address in 'customers' table

    customers_by_email = {}

    for row in customers_clean:

        email = row["email"]

        if email not in customers_by_email:
            customers_by_email[email] = row

    customers_clean = list(customers_by_email.values())

    show_clean_rows("\n C) Clean customers", customers_clean, customer_columns)

    # d - The test record (customer_id = 24) is already removed in step (a)

    # e - Standardize city names in the 'customers' table


    customers_clean = standardized_city_names(customers_clean)
    show_clean_rows("Standardized city names in 'customers_clean'", customers_clean[:5], customer_columns)


    # f - Replace invalid dates with empty fields


    customers_clean = replace_invalid_dates(customers_clean, 'registration_date')
    show_clean_rows("Clean customers_clean", customers_clean[11:12], customer_columns)

    orders_clean = replace_invalid_dates(orders_clean, 'order_date')
    show_clean_rows("Clean orders_clean", orders_clean[62:63], orders_columns)

    # g - Remove menu items with a price of zero or less (item_id = 337)

    menu_items_clean_rows = []

    for item in menu_items_clean:
        price = int(item['price'])

        if price <= 0:
            continue

        menu_items_clean_rows.append(item)

    menu_items_clean = menu_items_clean_rows

    show_clean_rows("Valid prices in the 'menu_items_clean'", menu_items_clean, menu_items_columns)


    # h - Change the commission rate for Burger House (restaurant_id = 4) from 15 to 0.15

    restaurants_clean = []

    for row in restaurants:
        clean_row = row.copy()

        if clean_row["restaurant_id"] == "4":
            clean_row["commission"] = "0.15"

        restaurants_clean.append(clean_row)


    restaurants_columns = [
        ("restaurant_id", "ID", 5),
        ("name", "Name", 20),
        ("city", "City", 15),
        ("cuisine", "Cuisine", 35),
        ("commission", "Commission", 15)
    ]
    show_clean_rows("Clean restaurants", restaurants_clean, restaurants_columns)


    # i - Standardize cuisine names in the 'restaurants' table.

    standardized_cuisine = []

    for row in restaurants_clean:
        clean_row = row.copy()
        clean_row["cuisine"] = row["cuisine"].strip().title()
        standardized_cuisine.append(clean_row)

    restaurants_clean = standardized_cuisine

    show_clean_rows("Clean restaurants", restaurants_clean, restaurants_columns)


    # j - Exclude menu item 338

    restaurant_ids = []

    for restaurant in restaurants_clean:
        restaurant_ids.append(restaurant["restaurant_id"])

    print("\nrestaurant_ids:",restaurant_ids)

    menu_items_clean_rows = []
    for item in menu_items_clean:

        if item["restaurant_id"] not in restaurant_ids:
            continue

        menu_items_clean_rows.append(item)

    menu_items_clean = menu_items_clean_rows
    show_clean_rows("No items ID = 338 in 'menu_items_clean'", menu_items_clean[-3:], menu_items_columns)

    # k - Exclude order 20061 from the cleaned 'orders'
    # Also exclude order items 123 and 124 from the cleaned 'order_items'


    customers_ids = []

    for customer in customers_clean:
        customers_ids.append(customer["customer_id"])

    print("\ncustomers_ids:",customers_ids)

    orders_clean_rows = []
    for order in orders_clean:

        if order["customer_id"] not in customers_ids:
            continue

        orders_clean_rows.append(order)

    orders_clean = orders_clean_rows
    show_clean_rows("No order ID = 20061 in 'orders_clean'", orders_clean, orders_columns)

    # Exclude order items 123 and 124

    order_ids = []
    for order in orders_clean:
        order_ids.append(order["order_id"])

    print("\n order_ids:", order_ids)

    order_items_clean_rows = []
    for item in order_items_clean:

        if item["order_id"] not in order_ids:
            continue

        order_items_clean_rows.append(item)

    order_items_clean = order_items_clean_rows
    show_clean_rows("No order items ID 123 and 124  in 'order_items_clean'", order_items_clean, order_items_columns)


    # l - Exclude order 20062 from the cleaned 'orders'

    couriers_ids = []
    for courier in couriers_clean:
        couriers_ids.append(courier["courier_id"])
    print("\ncouriers_ids:", couriers_ids)

    orders_clean_rows = []
    for order in orders_clean:

        if order["courier_id"] not in couriers_ids:
            continue

        orders_clean_rows.append(order)

    orders_clean = orders_clean_rows
    show_clean_rows("No order ID = 20062 in 'orders_clean'", orders_clean, orders_columns)

    # Also exclude order items 125 and 126 from the cleaned 'order_items'

    order_ids = []
    for order in orders_clean:
        order_ids.append(order["order_id"])

    print("\n order_ids:", order_ids)

    order_items_clean_rows = []
    for item in order_items_clean:

        if item["order_id"] not in order_ids:
            continue

        order_items_clean_rows.append(item)

    order_items_clean = order_items_clean_rows
    show_clean_rows("No order items ID 125 and 126 in 'order_items_clean'", order_items_clean, order_items_columns)


    # m - Exclude order item 134 from the cleaned 'order_items'

    menu_items_ids = []
    for item in menu_items_clean:
        menu_items_ids.append(item["item_id"])

    print("\n menu_items_ids:", menu_items_ids)

    order_items_clean_rows = []
    for order_item in order_items_clean:

        if order_item["item_id"] not in menu_items_ids:
            continue

        order_items_clean_rows.append(order_item)

    order_items_clean = order_items_clean_rows
    show_clean_rows("No order items ID 134 in 'order_items_clean'", order_items_clean, order_items_columns)


    # n - Replace negative delivery times with empty fields

    orders_clean_rows = []
    for order in orders_clean:
        clean_row = order.copy()

        delivery_minutes = clean_row["delivery_minutes"]

        if delivery_minutes != "" and int(delivery_minutes) < 0:
            clean_row["delivery_minutes"] = ""

        orders_clean_rows.append(clean_row)

    orders_clean = orders_clean_rows
    show_clean_rows("No negative time for ID 20064 in 'orders_clean'", orders_clean[-3:], orders_columns)


    # o - Replace ratings outside the range of 1 to 5 with empty fields in 'orders'

    orders_clean_rows = []

    for order in orders_clean:
        clean_row = order.copy()
        rating = clean_row["rating"]

        if rating != "" and (int(rating) < 1 or int(rating) > 5):
            clean_row["rating"] = ""

        orders_clean_rows.append(clean_row)


    orders_clean = orders_clean_rows
    show_clean_rows("No ratings outside the range of 1 to 5 in 'orders_clean'", orders_clean[-1:], orders_columns)

    # p - Remove order items with a quantity of zero or less

    order_items_clean_rows = []

    for item in order_items_clean:
        quantity = item["quantity"]

        if int(quantity) <= 0:
            continue

        order_items_clean_rows.append(item)

    order_items_clean = order_items_clean_rows
    show_clean_rows("No quantity less or equal to zero in 'order_items_clean'", order_items_clean, order_items_columns)

    # q - remove order item 133 and 135
    #  Order item 133 already removed under the step g - the price for its item_id = 337 was zero


    order_restaurant = {}
    for order in orders_clean:
        order_key = order["order_id"]
        restaurant_value = order["restaurant_id"]
        order_restaurant[order_key] = restaurant_value

    # print(order_restaurant)

    item_restaurant = {}
    for item in menu_items_clean:
        item_key = item["item_id"]
        restaurant_value = item["restaurant_id"]
        item_restaurant[item_key] = restaurant_value

    # print(item_restaurant)

    order_items_clean_rows = []

    for item in order_items_clean:
        order_id = item["order_id"]
        item_id = item["item_id"]

        # comparing keys from both dictionaries
        restaurant_of_order = order_restaurant[order_id]
        restaurant_of_item = item_restaurant[item_id]

        if restaurant_of_order != restaurant_of_item:
            continue

        order_items_clean_rows.append(item)

    order_items_clean = order_items_clean_rows
    show_clean_rows("Order items after step q)", order_items_clean, order_items_columns)


    # 1.5. -> Section 1.4. checks for related records as each table is cleaned.

    # 1.6. Print the row count for each table before and after cleaning.
    #      Save all six cleaned tables as CSV files.

    print(f"\nRestaurants: {len(restaurants)} rows\n"
        f"Restaurants_clean: {len(restaurants_clean)} rows")
    print(f"\nCustomers: {len(customers)} rows\n"
        f"Customers_clean: {len(customers_clean)} rows")
    print(f"\nCouriers: {len(couriers)} rows\n"
        f"couriers_clean: {len(couriers_clean)} rows")
    print(f"\nOrder_items: {len(order_items)} rows\n"
        f"Order_items_clean: {len(order_items_clean)} rows")
    print(f"\nMenu_items: {len(menu_items)} rows\n"
        f"Menu_items_clean: {len(menu_items_clean)} rows")
    print(f"\nOrders: {len(orders)} rows\n"
        f"Orders_clean: {len(orders_clean)} rows")

    # for item_id in ("305", "337", "338"):
    #     before = sum(1 for item in menu_items if item["item_id"] == item_id)
    #     after = sum(1 for item in menu_items_clean if item["item_id"] == item_id)
    #     print(f"Menu item {item_id}: {before} -> {after}")
    #
    # rows_305 = [item for item in menu_items if item["item_id"] == "305"]
    #
    # print(rows_305[0])
    # print(rows_305[1])
    # print("Identical rows:", rows_305[0] == rows_305[1])

    save_csv("restaurants_clean.csv",restaurants_clean)
    save_csv("customers_clean.csv",customers_clean)
    save_csv("couriers_clean.csv",couriers_clean)
    save_csv("order_items_clean.csv",order_items_clean)
    save_csv("menu_items_clean.csv",menu_items_clean)
    save_csv("orders_clean.csv",orders_clean)


if __name__ == "__main__":
    main()
