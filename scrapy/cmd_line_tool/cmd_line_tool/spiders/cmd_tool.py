#  #scrapy genspider cmd_tool https://quotes.toscrape.com/

# import scrapy


# class CmdToolSpider(scrapy.Spider):
#     name = "cmd_tool"
#     allowed_domains = ["quotes.toscrape.com"]
#     start_urls = ["https://quotes.toscrape.com/"]

#     def parse(self, response):
#         pass


# import scrapy


# class MySpider(scrapy.Spider):
#     name = "cmd_tool"
#     allowed_domains = ["example.com"]
#     start_urls = [
#         "http://www.example.com/1.html",
#         "http://www.example.com/2.html",
#         "http://www.example.com/3.html",
#     ]

#     def parse(self, response):
#         self.logger.info("A response from %s just arrived!", response.url)

# import scrapy


# class MySpider(scrapy.Spider):
#     name = "example.com"
#     allowed_domains = ["example.com"]
#     start_urls = [
#         "http://www.example.com/1.html",
#         "http://www.example.com/2.html",
#         "http://www.example.com/3.html",
#     ]

#     def parse(self, response):
#         for h3 in response.xpath("//h3").getall():
#             yield {"title": h3}

#         for href in response.xpath("//a/@href").getall():
#             yield scrapy.Request(response.urljoin(href), self.parse)

# import scrapy


# class MySpider(scrapy.Spider):
#     name = "myspider"

#     def __init__(self, category=None, *args, **kwargs):
#         super().__init__(*args, **kwargs)

#         if not category:
#             raise ValueError("Please provide a category")

#         self.start_urls = [
#             f"https://quotes.toscrape.com/tag/{category}/"
#         ]

#     def parse(self, response):
#         print(response.url)

#         for quote in response.css("div.quote"):
#             yield {
#                 "text": quote.css("span.text::text").get(),
#                 "author": quote.css("small.author::text").get(),
#                 "tags": quote.css("div.tags a.tag::text").getall()
#             }




import scrapy
from pydantic import BaseModel
from scrapy_spider_metadata import Args


class MyParams(BaseModel):
    pages: int


class BookSpider(Args[MyParams], scrapy.Spider):
    name = "bookspider"
    start_urls = ["http://books.toscrape.com/catalogue"]

    async def start(self):
        for start_url in self.start_urls:
            for index in range(1, self.args.pages + 1):
                yield scrapy.Request(f"{start_url}/page-{index}.html")

    def parse(self, response):
        book_links = response.css("article.product_pod h3 a::attr(href)").getall()
        for book_link in book_links:
            yield response.follow(book_link, self.parse_book)

    def parse_book(self, response):
        yield {
            "title": response.css("h1::text").get(),
            "price": response.css("p.price_color::text").get(),
        }