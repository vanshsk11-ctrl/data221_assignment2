import string
from collections import defaultdict #Got this from https://www.geeksforgeeks.org/python/defaultdict-in-python/



input_filename = "sample-file.txt"

#Remove all the white space for each line
translation_table = str.maketrans('', '', string.punctuation + string.whitespace)

#Creates a dictionary for the normalized line and that maps to a list of it's line number and the original line
normalized_lines = defaultdict(list)

#First line should be one
line_number = 1


input_file = open(input_filename, "r")

#For loop to read line-by-line to keep line numbers
for original_line in input_file:
    original_line = original_line.rstrip('\n') #Gets each line


    normalized_line =  original_line.lower().translate(translation_table)

    #If line is valid appends original line and line number to the dictionary with corresponding line
    if normalized_line:
        normalized_lines[normalized_line].append((line_number, original_line))

        line_number += 1

#List of lines that are almost the same
near_duplicate_lines = []

#For loop to check almost similar lines
for normalized_line, group_of_line in normalized_lines.items():

    if len(group_of_line) >= 2:
        near_duplicate_lines.append(group_of_line)

total_sets_of_lines = len(near_duplicate_lines)


#Display the first 2 groups of almost matching lines and total lines that fit the criteria
print(f"Total lines: {total_sets_of_lines}")
if total_sets_of_lines == 0:
    print("No duplicate lines found")
else:
    displayed_set_of_lines = min(2, total_sets_of_lines)

    for index in range(displayed_set_of_lines):
        line = near_duplicate_lines[index]

        for line_number, original_line in line:
            lowercase_line = original_line.lower()
            normalized_line = lowercase_line.translate(translation_table)
            print(f"{line_number}-> {normalized_line}")


