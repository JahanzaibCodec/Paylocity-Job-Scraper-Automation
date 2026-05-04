import scrapy
import json
import re

class PlayloSpider(scrapy.Spider):
    name = "playlo"
    start_urls = ["https://recruiting.paylocity.com/recruiting/jobs/All/471aa3fa-e6a2-4fad-9dd6-6c3e6badaab5/Gila-Regional-Medical-Center"]

    def parse(self, response):
        script_text = response.xpath('//script[contains(., "window.pageData")]/text()').get()
        json_str = re.search(r'({.*})' , script_text).group(1)
        data = json.loads(json_str)

        for job in data.get("Jobs", []):
            job_id = job.get("JobId")
            detail_url = f"https://recruiting.paylocity.com/Recruiting/Jobs/Details/{job_id}"

            yield scrapy.Request(
                url=detail_url,
                callback=self.parse_details,
                meta={'item_data': job}
            )

    def parse_details(self, response):
            item = response.meta["item_data"]

            item['FullDescription'] = response.xpath('//meta[@property="og:description"]/@content').get()

            item["JobLink"] = response.url

            yield item

