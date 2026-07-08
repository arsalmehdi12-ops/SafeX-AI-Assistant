import requests
from bs4 import BeautifulSoup
import os

urls = [
    "https://safexsolutions.com/",
    "https://safexsolutions.com/about",
    "https://safexsolutions.com/services",
    "https://safexsolutions.com/contact"
]

os.makedirs("data", exist_ok=True)

with open("data/safex.txt", "w", encoding="utf-8") as file:

    for url in urls:

        print(f"Scraping: {url}")

        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n")

        lines = [line.strip() for line in text.splitlines()]

        clean_text = "\n".join(line for line in lines if line)

        file.write(f"\n\n===== {url} =====\n\n")

        file.write(clean_text)

print("Website scraping completed.")