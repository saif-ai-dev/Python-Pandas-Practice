import pandas as pd

#Student Data
data = {
    "Name" : ["Saif", "kaif", "Mahek", "Shakeel", "Sheherbano"],
    "English" : [88, 78, 77, 90, 90],
    "Maths" : [90, 67, 50, 77, 78],
    "Science" : [77, 80, 80, 71, 67],
    "IT" : [95, 90, 97, 92, 94]
}

#creating dataframe
df = pd.DataFrame(data)

#Displaying student marks
print("STUDENT MARKS DATA")
print(df)

#calculating total marks
df ["Total"] = df["English"] + df["Maths"] + df["Science"] + df["IT"]

#calculating average marks
df ["Average"] = df[["English", "Maths", "Science", "IT"]].mean(axis=1)

#Finding top student
top_student = df.loc[df["Total"].idxmax()]
print("\nTOP STUDENT")
print(top_student)

#Finding weakest student
Weakest_student = df.loc[df["Total"].idxmin()]
print("\nWEAKEST STUDENT")
print(Weakest_student)

#Filtering high score
high_scorers = df[df["Average"] > 80]
print("\nSTUDENTS WITH ABOVE AVERAGE 80")
print(high_scorers)

#Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df[["English", "Maths", "Science", "IT"]].describe())
