# import scrapy


# class DuFactSpider(scrapy.Spider):
#     name = "du_fact"
#     allowed_domains = ["quotes.toscrape.com"]
#     start_urls = ["https://quotes.toscrape.com/"]

#     def parse(self, response):
#         yield response.css("title::text").getall()
#practice file

import scrapy


class FacultySpider(scrapy.Spider):

    name = "du_fact"

    allowed_domains = ["darshan.ac.in"]

    start_urls = [
        "https://darshan.ac.in/engineering/computer/faculty"
    ]

    def parse(self, response):
        # yield response
      

        for name in response.xpath("//h2/text()").getall():

            name = name.strip()

            if name:
                print(name)

                yield {"faculty_name": name}
