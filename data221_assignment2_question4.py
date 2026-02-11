import pandas as pd

#Load the student data
student_data = pd.read_csv('student-data.csv')

#Filter for the students that meet the requirements
high_engagement_filter = (
    (student_data["studytime"] >= 3) &
    (student_data['internet'] == 1) &
    (student_data['absences'] <= 5)
)

#Filer the students
filtered_student_data = student_data[high_engagement_filter]

amount_of_students = len(filtered_student_data)

#Computes the average grade
average_grade = filtered_student_data['grade'].mean()

#Saves data to a new csv file
filtered_student_data.to_csv('high_engagement.csv', index=False)

#Displays the average grade and the amount of students that qualified
print(f"The average grade is {average_grade:.2f}/20 for the {amount_of_students} students who were qualified for high engagement.")