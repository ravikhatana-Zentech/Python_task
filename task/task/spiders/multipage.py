import scrapy

class UsaSpider(scrapy.Spider):
    name = "mlp"
    allowed_domains = ["www.hindustantimes.com"]
    start_urls = ["https://www.hindustantimes.com/"]

    def parse(self, response):

        for artical in response.css("a.ht_premium_slider_card "):
            # titel = artical.css("::text").get()
            # img = artical.css("img ::attr(data-src)").get()
            url = artical.css(" ::attr(href)").get()
            # cat = artical.css("a ::text").getall()[-1]
            
            if url:
                url = response.urljoin(url)
                yield scrapy.Request(url,callback = self.get_content)

    def get_content(self,response):
        yield{
            "article titel":response.css("h1 ::text").get(),
            "img" : response.css("img ::attr(data-src)").get(),
            "url :": response.url,
            "Author name":response.css("a.authorNameClick ::text").get(),
            "Published date":response.css("span.jsx-f62bd3865ef5befd ::text").get(),
            "Article Description" : response.css("h2 ::text").get(),
            "Article content":response.css("p ::text").get(),
            # "Artical category":cat
        }
        