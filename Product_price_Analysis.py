import pandas as pd

#product data
data = {
    "product" : ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Headphones"],
    "Category" : ["Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories"],
    "Price" : [55000, 800, 1500, 1200, 8500, 2500],
    "Quantity" : [5, 20, 15, 8, 12 ,4]
}

#creating dataframe
df = pd.DataFrame(data)

print("product Details:")
print(df)

#Total number of products
print("\nTotal Products:", len(df))

#Highest priced product
highest_price = df["Price"].max()
print("\nHighest Price:", highest_price)

#Lowest priced product
lowest_price = df["Price"].min()
print("\nLowest Price:", lowest_price)

#Average product price
average_price = df["Price"].mean()
print("\nAverage Price:", average_price)

#Product with highest price
expensive_product = df.loc[df["Price"].idxmax()]
print("\nMost Expensive Product:")
print(expensive_product)

#Product with lowest price
cheapest_product = df.loc[df["Price"].idxmin()]
print("\nCheapest product:")
print(cheapest_product)

#products costing more than 5000
print("\nProducts Above 5000:")
print(df[df["Price"] > 5000])

#Total stock value
total_stock_value = (df["Price"] * df["Quantity"]).sum()
print("\nTotal Stock Value:", total_stock_value)