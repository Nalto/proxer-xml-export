import logging
import time

from jikanpy import Jikan
from scrapy import Spider

logger = logging.getLogger(__name__)


class MalSpider(Spider):
    name = 'proxer-mal'
    start_urls = ['https://proxer.me/user/715432/anime']

    def parse(self, response):
        jikan = Jikan()
        watched = response.css("table.inner")[0].xpath(".//tr")

        for anime in watched[2:]:

            mal = jikan.search('anime', anime.css("a.tip::text").get())
            time.sleep(1)
            for series in mal.get('data'):
                if series.get('type') == 'TV' or series.get('type') == 'Movie':
                    result = series
                    break
            yield {
                'series_animedb_id': result.get('mal_id'),
                'series_title': result.get('title'),
                'my_watched_episodes': result.get('episodes'),
                'my_status': 'Completed',
                'update_on_import': 1
            }
