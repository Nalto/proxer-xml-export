class FormatPipeline:

    def process_item(self, item, spider):
        for key, value in item.items():
            if value is not None:
                # if key == 'my_watched_episodes':
                #     item[key] = value.split(' / ')[0]
                if key == 'series_title':
                    item[key] = f"<![CDATA[{value}]]>"
        return item
