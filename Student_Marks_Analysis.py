import pandas as pd

data = {
    "Name" : ["Saif", "kaif", "Mahek", "Shakeel", "Sheherbano"],
    "English" : [88, 78, 77, 90, 90],
    "Maths" : [90, 67, 50, 77, 78],
    "Science" : [77, 80, 80, 71, 67],
    "IT" : [95, 90, 97, 92, 94]
}

df = pd.DataFrame(data)

print("STUDENT MARKS DATA")
print(df)

df ["Total"] = df["English"] + df["Maths"] + df["Science"] + df["IT"]

df ["Average"] = df[["English", "Maths", "Science", "IT"]].mean(axis=1)

top_student = df.loc[df["Total"].idxmax()]
print("\nTOP STUDENT")
print(top_student)

Weakest_student = df.loc[df["Total"].idxmin()]
print("\nWEAKEST STUDENT")
print(Weakest_student)

high_scorers = df[df["Average"] > 80]
print("\nSTUDENTS WITH ABOVE AVERAGE 80")
print(high_scorers)

print("\nSTATISTICAL SUMMARY")
print(df[["English", "Maths", "Science", "IT"]].describe())
