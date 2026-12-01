import scrapy


class ChurchillQuotesSpider(scrapy.Spider):
    name = "citations de Churchill"
    start_urls = ["https://evene.lefigaro.fr/citations/winston-churchill"]

    def parse(self, response):
        for cit in response.xpath('//article[@class="fig-quote"]'):
            text_value = cit.xpath('.//p[@class="fig-quote__text"]/a/text()').get()
            author = cit.xpath('.//a[@class="fig-link fig-credit__author"]/text()').get()

            if text_value and author:
                text_value = text_value.replace("“", "").replace("”", "").strip()
                author = author.strip()

                if author == "Winston Churchill":
                    yield {'text': text_value, 'author': author}