# Assignment 2

This repository contains solutions for Assignment 2. Each question is implemented in separate Python files, 
and all the scripts run without errors.

---

## File Descriptions

### Question 1 – Word Frequency Analysis  
Reads a text file, splits it into words, converts to lowercase, removes punctuation from word boundaries, 
keeps only tokens with at least two alphabetic characters, and prints the 10 most frequent words.

---

### Question 2 – Bigram Frequency Analysis  
Analyzes pairs of consecutive words (bigrams) from a text file. Performs the same word validation as Question 1, 
constructs bigrams using consecutive word pairs, counts their frequencies, and prints the 5 most frequent bigrams.

---

### Question 3 – Near-Duplicate Line Detection  
Identifies lines that become identical after converting to lowercase and removing all whitespace and punctuation. 
Prints the number of near-duplicate sets and displays the first two sets with the line numbers and the normalized text.

---

### Question 4 – Filtering Tabular Data  
Loads student data from CSV, filters students where studytime ≥ 3, internet = 1, and absences ≤ 5. 
Saves the filtered data to a new CSV file and prints the number of students and saved their average grade.

---

### Question 5 – Categorical Variables and Grouped Summary  
Creates a grade band column (Low: ≤9, Medium: 10-14, High: ≥15) and generates a grouped summary table 
showing number of students, average absences, and percentage with internet access for each band. 
Saves the summary table to CSV.

---

### Question 6 – Crime Level Categories and Unemployment Comparison  
Creates a binary risk category based on ViolentCrimesPerPop (HighCrime: ≥0.50, LowCrime: <0.50). 
Groups by risk category, calculates the average unemployment rate for each group, and prints the comparison 
to show which group has higher unemployment.

---

### Question 7 – Web Scraping: Title and Paragraph Extraction  
Scrapes the Data Science Wikipedia page using  BeautifulSoup. Extracts and prints the page title 
from the `<title>` tag and the first paragraph from the main content with at least 50 characters.

---

### Question 8 – Web Scraping: Section Headings Extraction  
Scrapes the Data Science Wikipedia page and extracts all `<h2>` section headings from the main content area. 
Removes [edit] text, excludes the headings containing "References", "External links", "See also", or "Notes", 
and saves the cleaned headings to a text file (one per line).

---

### Question 9 – Web Scraping: Table Data Extraction  
Scrapes the Machine Learning Wikipedia page and locates the first table with at least 3 data rows. 
Extracts headers from `<th>` tags or creates generic column names (col1, col2, etc.) if the headers don't exist, handles the missing values 
by padding with empty strings, and saves the table to CSV.

---

### Question 10 – Text File Search Function  
Defines a reusable function `find_lines_containing(filename, keyword)` that returns a list of 
(line_number, line_text) tuples for lines containing the keyword. 
Tests the function with 'lorem' as the keyword and prints the number of matches and the first 3 matching lines.

---