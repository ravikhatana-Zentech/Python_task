import scrapy

class UsaSpider(scrapy.Spider):
    name = "category"
    allowed_domains = ["www.hindustantimes.com"]
    start_urls = ["https://www.hindustantimes.com/"]

    def parse(self, response):

        for artical in response.css("div.home_section_feed_topCard "):
            titel = artical.css("::text").get()
            img = artical.css("img ::attr(data-src)").get()
            url = artical.css("a ::attr(href)").get()
            cat = artical.css("a ::text").getall()[-1]
            
            if (titel and cat=="trending"):
                url = response.urljoin(url)
                yield scrapy.Request(url,callback = self.get_content,cb_kwargs={"cat":cat})

    def get_content(self,response,cat):
        yield{
            "article titel":response.css("h1 ::text").get(),
            "img" : response.css("img ::attr(data-src)").get(),
            "url :": response.url,
            "Author name":response.css("a.authorNameClick ::text").get(),
            "Published date":response.css("span.jsx-f62bd3865ef5befd ::text").get(),
            "Article Description" : response.css("h2 ::text").get(),
            "Article content":response.css("p ::text").get(),
            "Artical category":cat
        }
        