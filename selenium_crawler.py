from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import json

def crawl_the_hindu(start_url, max_pages=10):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)
    visited = set()
    queue = [start_url]
    data = []

    while queue and len(visited) < max_pages:
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)

        try:
            print(f"🔎 Visiting: {url}")
            driver.get(url)
            time.sleep(4)

            soup = BeautifulSoup(driver.page_source, "html.parser")
            for tag in soup(["script", "style", "noscript"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)
            if len(text) < 500:
                print("⚠️ Skipping short content.")
                continue

            data.append({
                "url": url,
                "parent_url": "",
                "content": text
            })

            for a in soup.find_all("a", href=True):
                href = a["href"]
                if href.startswith("/") or "thehindu.com" in href:
                    full_url = "https://www.thehindu.com" + href if href.startswith("/") else href
                    if full_url not in visited:
                        queue.append(full_url)

        except Exception as e:
            print(f"❌ Failed on {url}: {e}")

    driver.quit()

    with open("crawled_pages.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"\n✅ DONE. Crawled {len(data)} pages.")

if __name__ == "__main__":
    crawl_the_hindu("https://www.thehindu.com/news/national", max_pages=10)
