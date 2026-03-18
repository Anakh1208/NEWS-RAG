import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import json
import time

visited = set()

def is_same_domain(base, target):
    return urlparse(base).netloc == urlparse(target).netloc

def extract_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    return soup.get_text(separator=" ", strip=True)

def extract_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    links = []
    for a in soup.find_all("a", href=True):
        href = urljoin(base_url, a["href"].split("#")[0])
        links.append(href)
    return links

def crawl(domain, max_pages=30):
    queue = deque([(domain, None)])  # (url, parent_url)
    result = []

    while queue and len(visited) < max_pages:
        url, parent_url = queue.popleft()
        if url in visited:
            continue

        # ✅ Allow only LearnKonnect catalog pages
        if not url.startswith("https://learnkonnect.lntedutech.com/catalog"):
            continue

        try:
            print(f"Crawling: {url}")
            response = requests.get(url, timeout=10)
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type:
                continue

            html = response.text
            text = extract_text(html)

            result.append({
                "url": url,
                "parent_url": parent_url,
                "content": text
            })
            visited.add(url)

            links = extract_links(html, url)
            for link in links:
                if is_same_domain(domain, link) and link not in visited:
                    queue.append((link, url))

            time.sleep(1)  # polite delay
        except Exception as e:
            print(f"Failed to fetch {url}: {e}")

    with open("crawled_pages.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"Crawling complete. {len(result)} pages saved to crawled_pages.json.")

if __name__ == "__main__":
    crawl("https://learnkonnect.lntedutech.com/catalog", max_pages=50)
