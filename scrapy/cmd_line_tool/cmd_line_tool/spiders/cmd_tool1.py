import scrapy


class CmdTool1Spider(scrapy.Spider):
    name = "cmd_tool1"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        pass
