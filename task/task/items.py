# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

# from dataclasses import dataclass


# @dataclass
# class TaskItem:
#     # define the fields for your item here like:
#     # name: str | None = None
#     pass


import scrapy

class MediaItem(scrapy.Item):
    # Input fields (must be lists of absolute URLs)
    file_urls = scrapy.Field()
    image_urls = scrapy.Field()
    
    # Output fields (populated automatically by Scrapy with download metadata)
    files = scrapy.Field()
    images = scrapy.Field()