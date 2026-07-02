import requests
from bs4 import BeautifulSoup

url = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0.0.0 Safari/537.36"
    )
}

html = requests.get(url, headers=headers).text

soup = BeautifulSoup(html, "html.parser")

print("TITLE:")
print(soup.title)

print("\n\nFORMS:")
print(len(soup.find_all("form")))

print("\n\nTABLES:")
print(len(soup.find_all("table")))

print("\n\nLINKS:")
print(len(soup.find_all("a")))

print("\n\nDIVS:")
print(len(soup.find_all("div")))