import matplotlib.pyplot as plt    #visualization
import pandas as pd      #data analysis

def load_and_clean_data(filepath):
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

    #extract best-selling hour
    data['Hour'] = data['Order Date'].dt.hour

    #calculate total sales per order
    data['Sales'] = data['Quantity Ordered'] * data['Price Each']

    #extract city from purchase address
    data['City'] = data['Purchase Address'].apply(lambda x: x.split(',')[1].strip())

    return data



#-----------------SALES BY MONTH----------------
def analyze_monthly_sales(data):
    #insight: Analyze monthly sales trends to identify seasonality and peak demand periods
    monthly_sales = data.groupby('Month')['Sales'].sum()

    monthly_sales.plot(kind='bar')
    plt.title("Total Sales per Month")
    plt.xlabel("Month")
    plt.ylabel("Sales ($)")
    plt.tight_layout()
    plt.savefig("outputs/monthly_sales.png", dpi=300, bbox_inches="tight")
    plt.show()

    peak_month = monthly_sales.idxmax()
    print(f"\nKey Insight: Highest sales occur in month {peak_month}.")


#-------------------SALES BY CITY------------------------
def analyze_city_sales(data):
    #insight: Identify top-performing cities by total revenue
    city_sales = data.groupby('City')['Sales'].sum().sort_values(ascending=False)

    city_sales.plot(kind='bar')
    plt.title("Total Sales by City")
    plt.xlabel("City")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/city_sales.png", dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nKey Insight: {city_sales.idxmax()} generates the highest revenue.")

#--------------BEST-SELLING PRODUCTS---------------------
def analyze_product_sales(data):
    #insight: Identify best-selling products to understand customer demand
    product_sales = data.groupby('Product')['Quantity Ordered'].sum().sort_values(ascending=False)

    product_sales.head(10).plot(kind='barh')
    plt.title("Top 10 Best-Selling Products: ")
    plt.xlabel("Quantity Sold")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig("outputs/product_sales.png", dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nKey Insight: {product_sales.idxmax()} is the best-selling product.")

#------------------SALES BY HOUR-----------------------
def analyze_hourly_sales(data):
    #insight: Analyze hourly sales to identify optimal sales times
    hourly_sales = data.groupby('Hour')['Sales'].sum()

    hourly_sales.plot(marker='o')
    plt.title("Sales by Hour")
    plt.xlabel("Hour")
    plt.ylabel("Sales ($)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/hourly_sales.png", dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nKey Insight: Peak sales occur around {hourly_sales.idxmax()}:00.")


def main():
    data = load_and_clean_data("sales_data.csv")

    analyze_monthly_sales(data)
    analyze_city_sales(data)
    analyze_product_sales(data)
    analyze_hourly_sales(data)

if __name__ == "__main__":
    main()