import json


class Item:
    def __init__(self, name, type, effect, description):
        self.name = name
        self.type = type
        self.effect = effect
        self.description = description

    def use(self):
        pass

    def equip(self):
        pass


def load_items():
    items = {}
    with open('assets/items.json') as f:
        dictionary = json.load(f)

    for k, v in dictionary.items():
        item = Item(v["name"], v["type"], v["effect"], v["description"])
        items[k] = item

    return items


loaded_items = load_items()
