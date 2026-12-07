# spiders/media_spider.py
import scrapy,asyncio,logging
from scrapy import Request
from task.items import MediaItem

class MediaSpider(scrapy.Spider):
    name = "img"
    start_urls = ["https://www.hindustantimes.com/"]

    async def parse(self, response):

        logging.info("requesting to new url for scrap images :")

        response = await Request("https://www.hindustantimes.com/htls", cookies={"name":"ravi","email":"rgkhatana@gmail.com"})
        item = MediaItem()

        print(f"cookies in Request header : {response.request.headers.getlist(b'cookie')}")
        print(f"cookies in response header : {response.headers.getlist("set-cookie")}")

        
        print("wait 10 second :")
        await asyncio.sleep(10) 
        print("end of wait")  


        raw_images = response.css("img ::attr(src)").getall()
        item["image_urls"] = [response.urljoin(url) for url in raw_images]
        
        
        yield item


