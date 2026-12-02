# import scrapy
# from scrapy.linkextractors import LinkExtractor

# class QuotesLinkSpider(scrapy.Spider):
#     name = "link123"
#     allowed_domains = ["quotes.toscrape.com"]
#     start_urls = ["https://quotes.toscrape.com/"]

#     # Instantiate once as a class variable for better performance
#     link_extractor = LinkExtractor(
#         allow=r"/page/\d+/",       # Only match pagination links
#         deny=r"/tag/",            # Ignore tag links
#         restrict_css="ul.pager"   # Only look inside the pagination element
#     )

#     def parse(self, response):
#         # Extract matching Link objects from the response
#         links = self.link_extractor.extract_links(response)

#         for link in links:
#             yield {
#                 "url": link.url,
#                 "text": link.text.strip(),
#             }
#             # Optionally follow the extracted link
#             yield response.follow(link.url, callback=self.parse)


# import scrapy

# class QuotesSpider(scrapy.Spider):
#     name = "quotes"
#     start_urls = ["https://quotes.toscrape.com/"]

#     def parse(self, response):
#         for quote in response.css("div.quote"):
#             yield {
#                 "text": quote.css("span.text::text").get(),
#                 "author": quote.css("small.author::text").get(),
#             }


# # Overwrite output.json with the scraped data
# # scrapy crawl quotes -O output.json

# # Export to CSV instead
# # scrapy crawl quotes -O output.csv



# import scrapy

# class ApiQuotesSpider(scrapy.Spider):
#     name = "rv"
#     page = 1
#     start_urls = ["https://quotes.toscrape.com/"]

#     def parse(self, response):
#         # Parse the JSON response directly
#         data = response.json()
#         for quote in data["quotes"]:
#             yield {
#                 "text": quote["text"],
#                 "author": quote["author"]["name"],
#             }

#         # Check the JSON pagination flag
#         if data["has_next"]:
#             self.page += 1
#             next_url = f"https://quotes.toscrape.com{self.page}"
#             yield scrapy.Request(url=next_url, callback=self.parse)

# import scrapy
# from scrapy_playwright.page import PageMethod

# class DynamicQuotesSpider(scrapy.Spider):
#     name = "dy"

#     def start_requests(self):
#         yield scrapy.Request(
#             url="https://quotes.toscrape.com",
#             # meta={
#             #     "playwright": True,
#             #     "playwright_page_methods": [
#             #         # Pause until the JS-injected quote elements exist in the DOM
#             #         PageMethod("wait_for_selector", "div.quote"),
#             #     ],
#             # },
#             callback=self.parse,
#         )

#     def parse(self, response):
#         # Standard Scrapy CSS/XPath selectors work normally on the rendered response
#         for quote in response.css("div"):
#             yield quote


from itemloaders import ItemLoader
from itemloaders.processors import TakeFirst, MapCompose
from parsel import Selector

# 1. Define a custom loader with cleaning rules
class ProductLoader(ItemLoader):
    default_output_processor = TakeFirst()
    # Strip whitespace and remove '$' from the price
    price_in = MapCompose(str.strip, lambda x: x.replace('$', ''))

# 2. Sample HTML
html = '<div class="title">Wireless Mouse</div><span class="price"> $29.99 </span>'
selector = Selector(text=html)

# 3. Extract and load data
loader = ProductLoader(selector=selector)
loader.add_css('title', '.title::text')
loader.add_css('price', '.price::text')

item = loader.load_item()
print(item)
# Output: {'title': 'Wireless Mouse', 'price': '29.99'}
