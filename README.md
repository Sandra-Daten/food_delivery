# Food Delivery Data Analysis

This project uses Python and MySQL to clean and analyze food delivery data from six related CSV files covering customers, restaurants, couriers, menu items, orders, and order items. The cleaned files are imported into MySQL for analysis, and selected SQL results are cross-checked with a separate Python script.

## Project structure

```text
food_delivery/
├── data/                       # Six original CSV files
├── output/                     # Six cleaned CSV files
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_create_tables.sql
│   ├── 03_queries.sql
│   └── 04_updates.sql
├── clean_data.py               # Data quality checks and cleaning
├── cleaning_plan.py            # Cleaning decisions and supporting checks
├── analysis.py                 # Analysis of the cleaned CSV files
├── helpers.py                  # CSV input/output and date validation
├── zadatak.txt                 # Project brief
├── .gitignore
└── README.md
```

## Data quality and cleaning

| Issue found | How it was handled |
| --- | --- |
| Identical rows and duplicate customer emails | Kept the first occurrence and removed the extra copies. |
| Test customer with a missing city | Removed the test record. |
| Inconsistent city and cuisine names | Trimmed whitespace and standardized capitalization. |
| Invalid dates, negative delivery duration, and an out-of-range rating | Kept the affected records and cleared the invalid fields because their correct values were unknown. Blank ratings were preserved. |
| Menu item with a zero price and order items with non-positive quantities | Removed the affected rows. |
| Restaurant commission recorded as `15` | Corrected it to `0.15`, assuming the intended rate was 15%. |
| Missing customer, courier, restaurant, or menu item references | Removed affected records and any order items that referenced a removed order or menu item. |
| Order item linked to a menu item from a different restaurant | Removed the affected order item. |

The cleaning script preserves the original files in `data/` and writes the cleaned files to `output/`.

## How to run

1. **Python cleaning.** From the project root, run `python3 clean_data.py` to check the original data and regenerate the six cleaned CSV files.
2. **MySQL setup and queries.** Run `sql/01_create_database.sql` and then `sql/02_create_tables.sql`. 
Import the cleaned CSVs from `output/` into their corresponding tables in this order: restaurants, customers, couriers, menu items, orders, and order items. 
Use the first CSV row as the header and import blank dates, ratings, and delivery durations as SQL `NULL`. Then run `sql/03_queries.sql`.
3. **Python analysis.** Run `python3 analysis.py` from the project root. Compare its results with the SQL queries using the same cleaned data.
4. **SQL updates.** Run `sql/04_updates.sql` after the Python and SQL comparisons. The script changes prices and other database records, so its results apply to a different state of the database.

## Key results

These results use the cleaned data before the SQL updates.

| Metric                                                    |                           Result | Where to check                                                       |
|-----------------------------------------------------------|---------------------------------:|----------------------------------------------------------------------|
| Cleaned orders                                            |                               63 | Python analysis, section 3.1                                         |
| Cleaned order items                                       |                              128 | Python analysis, section 3.1                                         |
| Total food sales                                          |                       158,110.00 | Python section 3.2 and the sum of the order totals from SQL query 10 |
| Courier with the most deliveries                          |         ID 6, with 12 deliveries | Python section 3.3 and SQL query 7                                   |
| Total revenue from delivery fees                          |                         8,850.00 | Python section 3.1 and SQL query 18                                  |
| Restaurant with the highest food sales | Pizzeria Napoli (ID 1), 29,986.00 | Python section 3.4 and SQL query 16                                  |
| Average order rating                      |         3.52 | Python section 3.5                                                   |

Python section 3.1 and SQL query 18 calculate total delivery fees. Python section 3.4 and SQL query 16 calculate food sales by restaurant. The Python analysis also calculates the average rating across rated orders.
