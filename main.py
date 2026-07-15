import logging

from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings

from src.spiders.proxerToMal import MalSpider

logger = logging.getLogger(__name__)

settings = get_project_settings()
process = CrawlerProcess(settings)
process.crawl(MalSpider)
process.start()
