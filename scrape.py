from playwright.sync_api import sync_playwright

url = "https://www.shl.com/products/product-catalog/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto(url, wait_until="networkidle")

    print("Title:", page.title())

    html = page.content()

    print("HTML length:", len(html))

    with open("rendered_catalog.html", "w", encoding="utf-8") as f:
        f.write(html)

    browser.close()