from bs4 import BeautifulSoup
import requests




#My program was not working, so I asked ChatGPT, and they told me to check the status code
#After that I got status code 403 it told me putting this User Agent will fix the issue

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get("https://en.wikipedia.org/wiki/Data_science", headers=headers, timeout=10)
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

#Find all h2 headings
h2_headings = content_div.find_all("h2")

#Exclude headings that contain those words
exclude_words = ["References", "External links", "See also", "Notes" ]

cleaned_headings = []

for heading in h2_headings:
    heading_text = heading.get_text()

    #Remove "[edit]" or whitepsace
    heading_text = heading_text.replace('[edit]', '')

    heading_text = heading_text.strip()

    #Remove headings that are invalid
    should_exclude = False
    for exclude_word in exclude_words:
        if exclude_word in heading_text:
            should_exclude = True
            break

    #Append headings that are valid
    if not should_exclude and heading_text:
        cleaned_headings.append(heading_text)

i = 1
#Dsiplay headings on console
for heading in cleaned_headings:
    print(f"{i}. {heading}")
    i+= 1


output_file = open("headings.txt", "w")
#Save each heading to a new file "headings.txt"
for heading in cleaned_headings:
    output_file.write(heading + "\n")

#Close the new file
output_file.close()

