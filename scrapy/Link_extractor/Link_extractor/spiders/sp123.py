import scrapy


class Sp123Spider(scrapy.Spider):
    name = "sp123"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        pass
