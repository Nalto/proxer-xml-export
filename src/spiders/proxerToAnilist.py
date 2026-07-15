import logging
import time
import requests

from scrapy import Spider

logger = logging.getLogger(__name__)

url = "https://graphql.anilist.co"
search = '''
query ($search: String!) {
  Page {
    media(search: $search, type: ANIME) {
      id
      title {
        romaji
        english
        native
      }
      format
      episodes
    }
  }
}
'''

class AnilistSpider(Spider):
    name = 'proxer-anilist'
    start_urls = ['https://proxer.me/user/715432/anime']

    def __init__(self, access=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.access_token = access

    def parse(self, response):
        watched = response.css("table.inner")[0].xpath(".//tr")
        headers = {
            f"Authorization": f"Bearer {self.access_token}"
        }

        if not self.access_token:
            raise Exception("No access token")

        for anime in watched[2:]:

            search_result = requests.post(url, json={"query": search, "variables": {'search': anime.css("a.tip::text").get()}}, headers=headers)
            time.sleep(2)
            result = None
            for series in search_result.json().get('data').get('Page').get('media'):
                result = None
                anime_type = anime.xpath('.//td[3]/text()')
                if len(anime_type) == 1:
                    anime_type = anime_type.get()
                else:
                    anime_type = anime_type[1].get()
                if anime_type == 'TV':
                    if series.get('format') == 'TV' or series.get('format') == 'ONA':
                        result = series
                        break
                if series.get('format') == anime_type.upper():
                    result = series
                    break
            if result is None:
                continue
            yield {
                'mediaId': result.get('id'),
                'title': result.get('title').get('romaji'),
                'my_watched_episodes': result.get('episodes'),
                'my_status': 'COMPLETED'
            }
