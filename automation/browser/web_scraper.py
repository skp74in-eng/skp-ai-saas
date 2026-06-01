class WebScraper:
    async def scrape(self, url: str):
        return {
            "url": url,
            "status": "scraped"
        }

web_scraper = WebScraper()