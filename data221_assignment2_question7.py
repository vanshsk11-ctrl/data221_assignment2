from bs4 import BeautifulSoup
import requests


headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
#My program was not working, so I asked ChatGPT, and they told me to check the status code
#After that I got status code 403 it told me putting this User Agent will fix the issue

response = requests.get("https://en.wikipedia.org/wiki/Data_science", headers=headers, timeout=10)
#Makes sure you can successfully access the website
if response.status_code == 200:
    print("Successfully fetched the webpage!")
else:
    print(f"Failed to fetch webpage. Status code: {response.status_code}")
    exit()

#Parse HTML using beautiful soup
soup = BeautifulSoup(response.content, "html.parser")

#Get the page title
title_tag = soup.find("title")

#If title exists than print it
if title_tag:
    page_title = title_tag.get_text()
    print(page_title)
else:
    print("No title found")

#Find the main article content
content_div = soup.find("div", id = "mw-content-text")

#Get the first paragraph that has at least 50 characters
if content_div:
    paragraphs = content_div.find_all("p")
    first_paragraph = ""
    for paragraph in paragraphs:
        text = paragraph.get_text().strip()

        if len(text) >= 50:
            first_paragraph = text
            break

    #Prints first valid paragraph if it exists
    if first_paragraph:
        print(first_paragraph)
    else:
        print("No paragraph found with at least 50 characters")
else:
    print("Could not find any main content div")



