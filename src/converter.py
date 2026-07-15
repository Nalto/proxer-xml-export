import json
import xml.etree.ElementTree as ET

root = ET.Element("myanimelist")
tree = ET.ElementTree(root)
with open('result.json', 'r', encoding='utf-8') as f:
    json_content = json.loads(f.read())

def build_tree(element, data):
    if isinstance(data, dict):
        for key, val in data.items():
            sub_elem = ET.SubElement(element, key)
            build_tree(sub_elem, val)
    elif isinstance(data, list):
        for item in data:
            item_elem = ET.SubElement(element, "anime")
            build_tree(item_elem, item)
    else:
        element.text = str(data)

build_tree(root, json_content)

tree.write('proxer.xml')