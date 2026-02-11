import csv

from bs4 import BeautifulSoup
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
#My program was not working, so I asked ChatGPT, and they told me to check the status code
#After that I got status code 403 it told me putting this User Agent will fix the issue

response = requests.get("https://en.wikipedia.org/wiki/Machine_learning", headers=headers, timeout=10)
#Makes sure you can successfully access the website
if response.status_code == 200:
    print("Successfully fetched the webpage!")
else:
    print(f"Failed to fetch webpage. Status code: {response.status_code}")
    exit()

#Parse HTML using beautiful soup
soup = BeautifulSoup(response.content, "html.parser")

#Find the main article content
content_div = soup.find("div", id = "mw-content-text")

if not content_div:
    print("Could not find content div")
    exit()

#Find all tables
tables = content_div.find_all("table")
print(f"Found {len(tables)} tables on the page")

selected_table = ''

#Find the first table in the main content that has at least 3 data rows
for table in tables:
    rows = table.find_all("tr")

    data_rows = 0
    for row in rows:
        if row.find_all("td"):
            data_rows += 1

    if data_rows >= 3:
        selected_table = table
        print(f"Found a table with {data_rows} data rows!")
        break

#If can't find one then exits program
if not selected_table:
    print("No table with at least 3 data rows found.")
    exit()

table_data = []

rows = selected_table.find_all("tr")

#Extract the headers fi they exist if not, generate col1, col2, col3, etc.
header_row = ''
for row in rows:
    headers = row.find_all("th")
    #Checks if the header exists
    if headers:
        header_row = [header.get_text().strip() for header in headers]
        break
#If they header does not exist generate default column names col1, col2, col3, etc.
if not header_row:
    first_data_row = ''
    for row in rows:
        cells = row.find_all('td')
        if cells:
            first_data_row = cells
            break

    #If the amount of rows to generate headers
    if first_data_row:
        number_of_columns = len(first_data_row)
        header_row = [f'col{i + 1}' for i in range(number_of_columns)]
    else:
        header_row = ['col1', 'col2', 'col3']
#Add the header row
table_data.append(header_row)
number_of_columns = len(header_row)

#Extract all the data rows from the tab;e
for row in rows:
    cells = row.find_all('td')
    #Clean the data cells
    if cells:
        row_data = [cell.get_text().strip() for cell in cells]
        #Add white space to pad rows
        while len(row_data) < number_of_columns:
            row_data.append('')

        if len(row_data) > number_of_columns:
            row_data = row_data[:number_of_columns]
        #Append the clean row to the table
        table_data.append(row_data)


output_file = open('wiki_table.csv', 'w', newline='')

#Create a csv_writer object
csv_writer = csv.writer(output_file) #Got this idea from https://www.geeksforgeeks.org/python/writing-csv-files-in-python/

#Write each valid row to the CSV file
for row in table_data:
        csv_writer.writerow(row)

#Close the file
output_file.close()
