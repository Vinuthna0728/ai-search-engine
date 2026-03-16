import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import time


class WebCrawler:

    def __init__(self, seed_urls, max_pages=10):
        self.seed_urls = seed_urls
        self.max_pages = max_pages
        self.visited = set()
        self.pages = []

    def crawl(self):

        queue = list(self.seed_urls)

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        while queue and len(self.visited) < self.max_pages:

            url = queue.pop(0)

            if url in self.visited:
                continue

            try:
                print("Crawling:", url)

                response = requests.get(url, headers=headers, timeout=10)

                time.sleep(1)

                soup = BeautifulSoup(response.text, "html.parser")

                paragraphs = soup.find_all("p")
                text = " ".join([p.get_text() for p in paragraphs])

                self.pages.append({
                    "url": url,
                    "content": text
                })

                self.visited.add(url)

                links = self.extract_links(soup, url)

                for link in links:
                    if link not in self.visited and link not in queue:
                        queue.append(link)

            except Exception as e:
                print("Error:", e)

        return self.pages

    def extract_links(self, soup, base_url):

        links = []

        for tag in soup.find_all("a", href=True):

            link = urljoin(base_url, tag["href"])

            if link.startswith("https://en.wikipedia.org/wiki/") and ":" not in link:
                links.append(link)

        return links

    def save_pages(self):

        with open("data/crawled_pages.json", "w", encoding="utf-8") as f:
            json.dump(self.pages, f, indent=2)

        print("Pages saved to data/crawled_pages.json")