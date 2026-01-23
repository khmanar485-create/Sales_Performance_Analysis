# Sales Performance Analysis

## Project Overview
This project analyzes sales data for various products over 12-month period. The goal is to extract insights about sales trends, top-performing products, best-selling cities, and peak sales hours. It demonstrates data cleaning, exploratory data analysis (EDA), and visualization using Python and pandas/matplotlib. 

## Dataset
The dataset contains 11 columns: 

- `Order ID`: Unique identifier for each order
- `Product`: Name of the product purchased
- `Quantity Ordered`: Number of units ordered
- `Price Each`: Price per unit of the product
- `Order Date`: Date and time of the order
- `Purchase Address`: Shipping address of the order
- `Month`: Month extracted from the order date
- `Sales`: Total sales amount per order ('Quantity Ordered * Price Each')
- `City`: City extracted from the purchase address
- `Hour`: Hour extracted from the order date

The data was originally sourced from [KeithGalli's GitHub](https://github.com/KeithGalli/Pandas-Data-Science-Tasks).

## Key Insights
- **Monthly Sales:** Identifies peak months and seasonality trends.
- **City Sales:** Highlights the cities generating the most revenue.
- **Best-Selling Products:** Reveals top products driving sales.
- **Sales by Hour:** Determines optimal hours for sales and promotions.

## Technologies Used
- Python 3
- pandas for data manipulation
- matplotlib for data visualization

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/khmanar485-create/Sales_Performance_Analysis.git