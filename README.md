# Data Preprocessing

A practical data preprocessing project built with Python, Pandas, Matplotlib, and SQLite.

The project takes a raw market purchase dataset, detects common data quality problems, cleans and standardizes the data, checks the results, and stores both the original and cleaned versions in a SQLite database.

## Project Goal

The main goal is to turn a messy dataset into a cleaner and more consistent dataset that can be used for further analysis.

The project works with purchase records from a market and focuses on problems such as:

- Missing values
- Duplicate records
- Inconsistent category names
- Inconsistent text formatting
- Invalid or unrealistic numeric values
- Invalid dates
- Inconsistent payment and location values
- Inconsistent boolean values

## Technologies

- Python
- Pandas
- Matplotlib
- SQLite
- SQL basics

## Workflow

The project follows these main steps:

1. Read the raw CSV dataset.
2. Save the original dataset to the SQLite database.
3. Inspect the data using statistical summaries, data types, missing-value counts, and duplicate counts.
4. Visualize important numeric columns before cleaning.
5. Remove duplicates and fix inconsistent values.
6. Handle missing and invalid values using suitable rules based on the data.
7. Standardize categories, text values, dates, and other fields.
8. Recalculate values such as Total Spent when needed.
9. Visualize the data again after cleaning.
10. Take a random sample to check the cleaned data.
11. Save the cleaned dataset to the SQLite database.

## Database

The project uses SQLite through Python's sqlite3 module.

The database file is:

`database.db`

Two tables are used to keep the data versions separate:

### `unclean_version`

Stores the original dataset before preprocessing.

This table provides a reference for comparing the raw data with the cleaned data.

### `clean_version`

Stores the dataset after preprocessing and validation.

Keeping both versions makes it easier to track the effect of the cleaning process and compare the data before and after preprocessing.

## Data Cleaning

The cleaning process includes:

- Removing duplicate rows.
- Standardizing product categories.
- Cleaning customer IDs.
- Handling missing quantities.
- Detecting and removing unrealistic quantity values.
- Recovering missing item and price information when possible.
- Recalculating Total Spent from Price Per Unit × Quantity.
- Standardizing payment methods and locations.
- Converting discount values into a consistent numeric format.
- Standardizing order-size values.
- Converting dates to a consistent YYYY-MM-DD format.
- Removing invalid dates and dates outside the expected range.

## Visualization

The project uses Matplotlib to compare selected numeric columns before and after cleaning:

- Price Per Unit
- Quantity
- Total Spent

This helps verify whether the preprocessing process improved the quality and consistency of the data.

## Project Structure

```text
Data-Preprocessing/
│
├── main.py
├── data_dirty_v2.csv
├── database.db
└── README.md
```

## How to Run

Install the required Python packages:

```bash
pip install pandas matplotlib
```

Then run:

```bash
python main.py
```

The program creates or updates database.db and stores the raw and cleaned datasets in the two database tables.

## What I Learned

This project helped me practice:

- Data inspection and data quality analysis
- Data cleaning and preprocessing with Pandas
- Handling missing and inconsistent data
- Basic data visualization
- Working with SQLite databases
- Connecting Python data-processing code with a database
- Validating data before and after preprocessing

## Author

Mahmoud Medhat