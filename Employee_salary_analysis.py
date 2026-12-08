import pandas as pd

#Employee data
data = {
    "Name": ["Saif", "Nida", "Sana", "Farhan", "Kaif", "Zaid"],
    "Department": ["IT", "IT", "HR", "Sales", "Finance", "Sales"],
    "Age": [21, 20, 22, 24, 25, 26],
    "Salary": [50000, 50000, 45000, 30000, 47500, 25000]
}

#Creating DataFrame
df = pd.DataFrame(data)

#Displaying employee details
print("EMPLOYEE DETAILS")
print(df)

#Counting total employees
print("\nTotal Employees:", len(df))

#Finding Highest salary
highest_salary = df["Salary"].max()
print("\nHighest Salary", highest_salary)

#Finding Lowest salary
lowest_salary = df["Salary"].min()
print("\nLowest Salary:", lowest_salary)

#Calculating Average salary
average_salary = df["Salary"].mean()
print("\nAverage Salary:", average_salary)

#Finding employee with highest salary
top_employee = df.loc[df["Salary"].idxmax()]
print("\nHIGHEST PAID EMPLOYEE")
print("top_employee")

#Filtering employees with salary above 25000
high_salary = df[df["Salary"] > 25000]
print("\nEMPLOYEES WITH SALARY ABOVE 25000")
print(high_salary)

#Filtering employees from IT department
it_employees = df[df["Department"] == "IT"]
print("\nIT DEPARTMENT EMPLOYEES")
print(it_employees)

#Sorting employees by salary
sorted_employees = df.sort_values(by = "Salary")
print("\nEMPLOYEES SORTED BY SALARY")
print(sorted_employees)

#Sorting employees by salary in descending order
highest_paid = df.sort_values(by = "Salary", ascending = False)
print("\nHIGHEST TO LOWEST SALARY")
print(highest_paid)

