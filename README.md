# Python Beginner Projects

## Project Overview

This repository contains two beginner-friendly Python programs:

- A TikTok dataset analysis script using Pandas.
- A shopping cart and billing program that calculates discounts and displays a receipt.

The project demonstrates basic data cleaning and analysis, user input handling, loops, lists, and simple billing calculations.

## Repository Structure

```text
.
|-- Tiktok_dataset.py
|-- try.py
|-- tiktok_dataset.csv
|-- README.md
```

## `Tiktok_dataset.py`

This program reads a TikTok dataset, displays basic information, and performs data cleaning and analysis.

Features include:

- Reading a CSV file with Pandas.
- Displaying sample rows, columns, and dataset shape.
- Checking missing values and duplicate rows.
- Removing duplicate rows and rows with missing values.
- Sorting videos by view count and like count.
- Calculating total engagement and engagement rate.
- Calculating mean, maximum, minimum, median, and standard deviation.
- Exporting the cleaned DataFrame to `cleaned.csv`.

Division by zero is handled safely when calculating engagement rate.

## `try.py`

This program collects a customer's name, shopping cart items, and item prices, then generates a simple receipt.

Features include:

- Validating the number of items.
- Validating product prices.
- Storing item names and prices in a shopping cart.
- Calculating the total bill.
- Applying the existing discount rules.
- Printing item prices, discount, total bill, and amount to be paid.

## Technologies Used

- Python 3
- Pandas

## Installation

1. Install Python 3.
2. Clone the repository:

   ```bash
   git clone https://github.com/Vaidehi42/hackops26.git
   cd hackops26
   ```

3. Install Pandas:

   ```bash
   pip install pandas
   ```

## TikTok Dataset Requirements

The `Tiktok_dataset.py` script requires a CSV file named `tiktok_dataset.csv` in the same directory as the script.

The dataset must contain these columns:

- `video_view_count`
- `video_like_count`
- `video_share_count`
- `video_comment_count`

The script creates `cleaned.csv` after cleaning and analyzing the data.

## Execution

Run the TikTok data analysis program:

```bash
python Tiktok_dataset.py
```

Run the shopping cart and billing program:

```bash
python try.py
```

## Author

**Vaidehi Narvekar**

GitHub: https://github.com/Vaidehi42
