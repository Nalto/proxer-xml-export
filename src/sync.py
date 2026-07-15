import json
import time

import requests

url = "https://graphql.anilist.co"
auth_endpoint = "https://anilist.co/api/v2/oauth/token"

response = requests.post(auth_endpoint, json={
    "grant_type": "authorization_code",
    "client_id": 29075,
    "client_secret": "FkUwXldlZPpUnrlY5aeogYb174JTRfwxtmSJ5RnJ",
    "redirect_uri": "https://anilist.co/api/v2/oauth/pin",
    "code": "def50200af8a9fc36c9a924a280d75ad8254f4fe0877fdf0e239bce0e6dc8908d7e79c8037aeaab6142a9c285da30151b2d1881092c7075b67b25549e3ccbbc5784cee0808f68363bfdc48c7a8ddf4ca59eeb293cb2ced317baac83362014b60cc3fda0e6e1108dc3fcecaea3a988df0d83c7cbaeb79251b0270a29fc6459484cd0bd8b8e5655d5f446da913f3fcc0618e394ba6f31c1958f79a930994415b504b9c9aef652e66da6c6947a9bc3c00865d6fa7fe6f760efe453bc0cf577a687d1a21f7d089bf352ed559352280cc1731ecbedd0759d8cdab7fb85c38def61357e17f2d4dfff5f089ce00c7ae6bacf0135fa0805662e7aeeb26926d8fe95e7e457a5d72298235581ef87583da74a65891076c540ed92226ae9fd423f83119995dc1c52fb3077f4e7f7ccadce22e99cb281a31ec463e0b196dd18a8a8cd97b3eb0594131b90d9e3a9fd46c2ef3b74897c52225e5692431b2d3b770fb48004fd5982ab586dae67acec031d80b37888ac61bf30b"
})

access_token = response.json()["access_token"]
#access_token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImp0aSI6IjNjMzhlMDI2N2E4ZDk2NjM1ZTAzODZkMTY1YzMyNzE2Zjk4ODgzMTI0MGY1YWU4NGRkYzlhNDk1OGZhZTNlODBjZDMwYjM2YjkwMzMwZTBjIn0.eyJhdWQiOiIyOTA3NSIsImp0aSI6IjNjMzhlMDI2N2E4ZDk2NjM1ZTAzODZkMTY1YzMyNzE2Zjk4ODgzMTI0MGY1YWU4NGRkYzlhNDk1OGZhZTNlODBjZDMwYjM2YjkwMzMwZTBjIiwiaWF0IjoxNzU0MjMzMzM1LCJuYmYiOjE3NTQyMzMzMzUsImV4cCI6MTc4NTc2OTMzNSwic3ViIjoiNzQwNzIwOCIsInNjb3BlcyI6W119.mC3JoRC1N8M6itbsaxbyV0szHdUzeNNLudL7fOjjrLURS1Y4z7LIV9W7yjLtgRjNNx1PJNWRvXAW-3bt2c5gQco4m5ZbRt16jqOTax2_OdF1PnkxGRpUV3CkTR9klMKPH73Eofh_csdoZQ40B6fHf5nhiwMFOfXkXAOgir8jAY5AytOMdx4Xws8swIVjF2WiAvIqq-jvauYE4vEN9pXGoGpxpr-VIH_jVWhV2b6XlcBmVPGKJxBtzosBFwixck7Q2aq6MrjlD9UMocpbG2fJWPvwRz4TDLVmGDzvQOx40IDg30cFTYmor4q8-a-LAV5F9KuXAH1m9TqORjWpZwSL7JVIRNk3-IIL0-N4FNkbTnWB-zssql3fFDQJSoZuomQ66CPSjT9rdFngSK1x-ZVIqiKTohwgIiURGC2XdiRoxicxPIpBJLy5EDYmmaHxq45wdGGNbKJRNsGwNBkhk9T0KkUHUle545JtalZ2hypzhcHNSMuFIALqSEZDLP9jCdGA3fgGc5lfGk6GL-qst9RGh80IP40_R-VaO2f-9FlcQQcRMgwQJR5UM9LE9n6C3OfLGZ29r1Zxc1g12xjw0cCFUdCYfLto6CYo6riH6w1golTQUvamQYEVhqDaLB_cf9s5po9zpK5BMt3_iQppuPH_F_MLgdUYL2oJ9tkm8wWT-FM"
#print(access_token)

query = '''
mutation ($mediaId: Int, $my_status: MediaListStatus, $my_watched_episodes: Int) {
  SaveMediaListEntry(mediaId: $mediaId, status: $my_status, progress: $my_watched_episodes) {
    id
    status
    progress
    media {
      title {
        romaji
      }
    }
  }
}
'''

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

headers = {
    f"Authorization": f"Bearer {access_token}"
}

with open ('anilist.json', 'r', encoding='utf-8') as json_file:
    data = json.load(json_file)

for anime in data:
    response = requests.post(url, json={"query": query, "variables": anime}, headers=headers)
    print(response.status_code, anime.get('title'))
    time.sleep(2)

#variables = {
#    "mediaId": 52034,
#    "status": "COMPLETED",
#    "progress": 11
#}


#response = requests.post(url, json={"query": search, "variables": {'search': 'Oshi no Ko'}}, headers=headers)

print(response.json())