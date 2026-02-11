#Fucntion that returns a list of lines that contain a keyword

def find_lines_containing(filename, keyword):

    #Initializes the lines containing the word
    lines_with_keyword = []


    keyword_lowercase = keyword.lower()
    #Open file
    open_file = open(filename, 'r')
    #1st line should be one
    line_number = 1

    #For loop to check each line in the file
    for line_text in open_file:

        #Read line-by-line
        line_text = line_text.rstrip('\n')

        line_lower = line_text.lower()

        #Checks if the keyword is in the line
        if keyword_lowercase in line_lower:

            lines_with_keyword.append((line_number, line_text))#If the line contains the keyword, gets the line number and the line

        line_number += 1

    open_file.close()


    return lines_with_keyword

keyword = "lorem"
#Checks to see if the word lorem is in sample-file.txt
results = find_lines_containing("sample-file.txt", keyword)
#If there are matching show the first 3 lines that contain the word and the line number
if results:
    lines_to_show = min(3, len(results))
    print(f"First {lines_to_show} matching line(s):")

    for i in range(lines_to_show):
        line_number, line_text = results[i]
        print(f"Line {line_number}: {line_text}")

    #If there is more than 3 lines than let the user know
    if len(results) > 3:
        print(f"{len(results) - 3} more matching line(s)")
else:
    print(f"No lines containing '{keyword}' were found.")


