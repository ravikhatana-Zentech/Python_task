import scrapy


class ScrapingSpider(scrapy.Spider):
    name = "scraping"
    allowed_domains = ["www.usatoday.com"]
    start_urls = ["https://www.usatoday.com/"]

    def parse(self, response):
        pass
