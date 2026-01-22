import matplotlib.pyplot as plt    #visualization
import pandas as pd      #data analysis


#load csv file
data = pd.read_csv("sales_data.csv")
data = data.drop(columns=['Unnamed: 0'], errors='ignore')

#convert order date to datetime
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
#drop rows where conversion failed
data = data.dropna(subset=['Order Date'])

#Feature engineering:
#extract month from the order date
data['Month'] = data['Order Date'].dt.month

#calculate total sales per order
data['Sales'] = data['Quantity Ordered'] * data['Price Each']

#extract city from purchase address
data['City'] = data['Purchase Address'].apply(lambda x: x.split(',')[1].strip())

#-----------------SALES BY MONTH----------------
#insight: Analyze monthly sales trends to identify seasonality and peak demand periods
monthly_sales = data.groupby('Month')['Sales'].sum()
print("\nSales by Month: ")
print(monthly_sales)

monthly_sales.plot(kind='bar')
plt.title("Total Sales per Month")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.show()

print(
    f"\nKey Insight: The highest sales occur in month {monthly_sales.idxmax()} "
    f"with total sales of ${monthly_sales.max():.2f}."
)

#-------------------SALES BY CITY------------------------
#insight: Identify top-performing cities by total revenue
city_sales = data.groupby('City')['Sales'].sum().sort_values(ascending=False)
print("\nSales by City: ")
print(city_sales)

city_sales.plot(kind='bar')
plt.title("Total Sales by City")
plt.xlabel("City")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

top_city = city_sales.idxmax()
print(
    f"\nKey Insight: {top_city} generates the highest revenue, "
    f"indicating strong market demand in this city."
)

#--------------BEST-SELLING PRODUCTS---------------------
#insight: Identify best-selling products to understand customer demand
product_sales = data.groupby('Product')['Quantity Ordered'].sum().sort_values(ascending=False)
print("\nBest selling products: ")
print(product_sales)

product_sales.head(10).plot(kind='barh')
plt.title("Top 10 Best-Selling Products: ")
plt.xlabel("Quantity Sold")
plt.ylabel("Products")
plt.tight_layout()
plt.show()

best_product = product_sales.idxmax()
print(
    f"\nKes Insight: '{best_product}' is the most sold product, "
    f"indicating high customer demand and strong product-market fit"
)

#------------------SALES BY HOUR-----------------------
#insight: Analyze hourly sales to identify optimal sales times
hourly_sales = data.groupby('Hour')['Sales'].sum()
print("\nSales by Hour: ")
print(hourly_sales)

hourly_sales.plot(marker='o')
plt.title("Sales by Hour")
plt.xlabel("Hour")
plt.ylabel("Sales ($)")
plt.grid(True)
plt.tight_layout()
plt.show()

peak_hour = hourly_sales.idxmax()
print(
    f"\nKey Insight: Sales peak around {peak_hour}:00, "
    f"suggesting optimal timing for promotions and staffing."
)


#-----------FINAL CHECK---------------------
print("\nFinal Data Snapshot: ")
print(data.head())
print(data.info())