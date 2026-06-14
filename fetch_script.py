from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import json
import os

def fetch_user_data(user_id="1936609590"):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=chrome_options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # Fetch user page
    print(f"Loading user {user_id}...")
    driver.get(f"https://xueqiu.com/u/{user_id}")
    time.sleep(5)  # Wait for SPA to render posts

    # Scroll a bit to make sure posts load
    driver.execute_script("window.scrollTo(0, 1000);")
    time.sleep(2)

    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')

    username = ""
    # Try to extract username
    title = soup.find("title")
    if title:
        username = title.text.split("-")[0].strip().replace("\xa0", "")

    print(f"Found username: {username}")

    # Extract bio/profile
    bio = ""
    desc_div = soup.find("div", class_="profiles__desc")
    if desc_div:
        bio = desc_div.get_text(separator="\n", strip=True)

    if not bio:
        # fallback
        bio_p = soup.find("div", class_="profiles__verify-info")
        if bio_p:
            bio = bio_p.get_text(separator="\n", strip=True)

    # Also get location
    location = ""
    loc_div = soup.find("div", class_="profiles__verify-info")
    if loc_div:
        location = loc_div.get_text(separator=" ", strip=True)

    # Extract posts
    posts = []
    # Let's see what class posts use...
    # In earlier output, "timeline__item" was not found, but it has content
    # Let's find elements that have time and content
    # The structure might be <article>, or we can just grab text blocks
    # Actually, Xueqiu usually uses <div class="timeline__item__main"> or similar, but maybe obfuscated.
    # We will grab <div class="timeline__item"> or just look for the main content container

    articles = soup.find_all("div", class_=lambda x: x and 'timeline' in x)
    for a in articles:
        text = a.get_text(separator="\n", strip=True)
        # Avoid extremely short/meaningless ones or duplicates
        if len(text) > 20 and text not in [p['text'] for p in posts]:
            posts.append({
                "text": text,
                "html": str(a)
            })

    driver.quit()

    return {
        "user_id": user_id,
        "username": username,
        "bio": bio,
        "location": location,
        "posts": posts,
        "raw_html": html
    }

if __name__ == "__main__":
    data = fetch_user_data("1936609590")
    with open("extracted_data.json", "w", encoding="utf-8") as f:
        # Don't save raw_html to json to keep it clean, save it separately
        html = data.pop("raw_html")
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open("user_page.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Done. Saved extracted_data.json.")
