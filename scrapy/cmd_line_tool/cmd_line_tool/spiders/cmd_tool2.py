import scrapy


class CmdTool2Spider(scrapy.Spider):
    name = "cmd_tool2"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        pass
