import scrapy
from project1.items import Project1Item

class QuotesSpider(scrapy.Spider):
    name = "quotes"  # This is the spider name you use in the crawl command
    start_urls = [
        "http://quotes.toscrape.com/"
    ]

    def parse(self, response):
        for quote in response.css("div.quote"):
                 item= Project1Item()
                 item['title']= quote.css("span.text::text").get()
                 item['author'] =quote.css("small.author::text").get()
                 item['tag']= quote.css("div.tags a.tag::text").getall()
                 yield item

        # Follow pagination link
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, self.parse)
