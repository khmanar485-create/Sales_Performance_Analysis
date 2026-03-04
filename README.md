# Sales Performance Analysis

## Project Overview 
A data analysis project that explores 12 months of sales data to uncover revenue trends, best-selling products, top-performing cities, and peak sales hours.
The project demonstrates **data cleaning, exploratory data analysis (EDA), and visualization** using Python.

## Business Problem 
Companies generate large volumes of sales data but often struggle to transform it into actionable insights.
This project answers key business questions such as:
- Which months generate the highest revenue?
- Which cities and products drive the most sales?
- At what hours are customers most likely to purchase?

## Dataset
- **Records:** 185,000+ sales transactions 
- **Time period:** 12 months
- **Source:** Public dataset from Keith Galli

### Main Columns:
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

## Approach
- **Cleaned & prepared** raw sales data (handled missing values, corrected data types)
- **Engineered features** (Month, City, Hour, Total Sales)
- **Analyzed trends** across time, location, and products
- **Visualized insights** using high-quality charts for clear interpretation

## Key Insights
- Identified **peak sales months** and seasonal patterns 
- Determined **top-performing cities** by revenue
- Highlighted **best-selling products** and underperforming items
- Discovered **optimal sales hours**, useful for marketing and promotions

These insights simulate how a data analyst supports business decisions related to inventory planning, marketing timing, and regional sales strategy.

## Visual Insights
![Monthly Sales Trend](outputs/monthly_sales.png)
*Figure 1: December shows the highest sales, peak holiday season*
![Sales by City](outputs/city_sales.png)
*Figure 2: San Francisco leads in revenue, top-performing market*
![Best-Selling Products](outputs/product_sales.png)
*Figure 3: AAA Batteries (4-pack) is the best-selling product*
![Peak Sales Hours](outputs/hourly_sales.png)
*Figure 4: 7:00 PM is the optimal time for promotions*

### Business Recommendations 
- **Marketing:** Schedule promotions around 7:00 PM for maximum impact.
- **Inventory:** Stock up on AAA Batteries and prepare for December rush.
- **Regional Strategy:** Focus resources on San Francisco while exploring growth in other cities.
  
## Project Structure 
Sales_Performance_Analysis/
|
|-- data/ # Raw sales data
|-- outputs/ # Generated charts and figures 
|-- sales_analysis.py # Main analysis script
|-- requirements.txt # Project dependencies
|-- README.md # Project documentation 

## Software Engineering Practices
- Modular Python script with reusable functions
- Clear project structure separating data, logic, and outputs
- Version-controlled using Git and GitHub 
- Reproducible environment using requirements.txt

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/khmanar485-create/Sales_Performance_Analysis.git

2. Install dependencies:
    ```bash
   pip install -r requirements.txt

3. Run the analysis:
    ```bash
   python sales_analysis.py
