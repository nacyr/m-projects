import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
fuel_prices = pd.read_csv("fuel_price.csv")

# Rename column for easier use
fuel_prices.rename(columns={"price_naira_per_litre": "price"}, inplace=True)

# Display dataset
print("\nDataset Preview:")
print(fuel_prices.head())

# Basic statistics
print("\nSummary Statistics:")
print(fuel_prices.describe())

# Average price by region
region_price = fuel_prices.groupby("region")["price"].mean()

print("\nAverage Fuel Price by Region:")
print(region_price)

# Find highest and lowest prices
print("\nMost Expensive State:")
print(fuel_prices.loc[fuel_prices["price"].idxmax()])

print("\nCheapest State:")
print(fuel_prices.loc[fuel_prices["price"].idxmin()])

# Detect possible manipulation (outliers)
mean_price = fuel_prices["price"].mean()
std_price = fuel_prices["price"].std()

outliers = fuel_prices[fuel_prices["price"] > mean_price + 2 * std_price]

print("\nPossible Price Manipulation:")
print(outliers)

# Visualization: Price by state
fuel_prices.sort_values("price").plot(
    x="state",
    y="price",
    kind="bar",
    figsize=(12,6)
)

plt.title("Fuel Price by State in Nigeria")
plt.ylabel("Price (₦)")
plt.show()

# Boxplot by region
sns.boxplot(x="region", y="price", data=fuel_prices)

plt.title("Fuel Price Distribution by Region")
plt.show()