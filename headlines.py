
import requests
from bs4 import BeautifulSoup

# BBC News website URL
url = "https://www.bbc.com/news"

# Send HTTP request
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find headlines
headlines = soup.find_all("h2")

# Print top 5 headlines
print("Top 5 BBC News Headlines:\n")

for i, headline in enumerate(headlines[:5], start=1):
    print(f"{i}. {headline.get_text(strip=True)}")
