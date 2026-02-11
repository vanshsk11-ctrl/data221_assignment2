
import pandas as pd
import numpy as np

#Load the student data
student_data = pd.read_csv("student-data.csv")

#Create grade_band based on the 3 different sections
student_data["grade_band"] = np.where(student_data["grade"] <= 9, "Low",
np.where(student_data["grade"] <= 14, "Medium","High")
)

#Group by grades and compute the needed statistics
summary_table = student_data.groupby("grade_band").agg(
    number_of_students = ("grade", "count"),
    average_absences = ("absences", "mean"),
    total_students_with_internet = ("internet", "sum"),
    total_students = ("internet","count")
).reset_index()

#Compute the percentage of students with internet
summary_table["percentage_with_internet"] = (
    summary_table["total_students_with_internet"]/ summary_table["total_students"]
) *100

#Drop the unnecessary data
summary_table = summary_table.drop(columns= ["total_students_with_internet", "total_students"])


#Saves data to new csv
summary_table.to_csv("student_bands.csv", index=False)
