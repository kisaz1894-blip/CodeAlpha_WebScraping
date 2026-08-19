import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website jisse data nikalna hai
url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

# Saare quotes nikalna
quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").get_text()
    author = quote.find("small", class_="author").get_text()
    tags = [tag.get_text() for tag in quote.find_all("a", class_="tag")]
    
    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

# Data ko CSV me save karna
df = pd.DataFrame(quotes_data)
df.to_csv("quotes_dataset.csv", index=False, encoding="utf-8")

print("Data Scraped Successfully!")
print(df.head())
