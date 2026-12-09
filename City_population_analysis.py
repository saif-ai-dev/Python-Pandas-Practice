import pandas as pd 

#City data
data = {
    "City": ["Mumbai", "Delhi", "Pune", "Bangalore", "Chennai", "Hyderabad"],
    "State": ["Maharashtra", "Delhi", "Maharashtra", "Karnataka", "Tamil Nadu", "Telangana"],
    "Population": [12400000, 11000000, 3100000, 8400000, 7100000, 6800000],
    "Area": [603, 1484, 331, 709, 426, 650]
}

#Creating DataFrame
df = pd.DataFrame(data)

#Displaying City details
print("CITY POPULATION DATA")
print(df)

#Counting Total cities
print("\nTotal Cities:", len(df))

#Finding Highest Population
highest_population = df["Population"].max()
print("\nHighest Population", highest_population)

#Finding Lowest Population
lowest_population = df["Population"].min()
print("\nLowest Population", lowest_population)

#Calculating Average Population
average_population = df["Population"].mean()
print("\nAverage Population", average_population)

#Finding City with Highest Population
largest_city = df.loc[df["Population"].idxmax()]
print("\nCITY WITH HIGHEST POPULATION")
print(largest_city)

#Filtering Cities with population above 7000000
high_population = df[df["Population"] > 7000000]
print("\nCITIES WITH POPULATION ABOVE 7000000")
print(high_population)

#Filtering cities in maharashtra
maharashtra_cities = df[df["State"] == "Maharashtra"]
print("\nCITIES IN MAHARASHTRA")
print(maharashtra_cities)

#Sorting cities by population
sorted_cities = df.sort_values(by = "Population")
print("\nCITIES SORTED BY POPULATION")
print(sorted_cities)