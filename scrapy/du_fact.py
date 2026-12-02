import scrapy


class DuFactSpider(scrapy.Spider):
    name = "du_fact"
    allowed_domains = ["darshan.ac.in"]
    start_urls = ["https://darshan.ac.in/faculty-list/btech-computer"]

    def parse(self, response):
        pass
