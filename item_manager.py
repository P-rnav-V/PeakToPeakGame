class Item:
    def __init__(self, name, item_type, description):
        """
        Base class for an item.
        :param name: The name of the item.
        :param item_type: Type of the item (e.g., 'armor', 'weapon').
        """
        self.name = name
        self.item_type = item_type
        self.description = description or f"A {item_type} named {name}."

    def to_dict(self):
        """Convert the Item instance into a dictionary for JSON serialization."""
        return {
            "name": self.name,
            "item_type": self.item_type,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        """Recreate an Item instance from a dictionary."""
        return cls(data["name"], data["item_type"], data["description"])


class EquippableItem(Item):
    def __init__(self, name, item_type, stats, description=None):
        """
        Class for equippable items like armor or weapons.
        :param name: The name of the item.
        :param item_type: 'armor' or 'weapon'.
        :param stats: A dictionary of stats the item affects (e.g., {'defense': 5}).
        """
        super().__init__(name, item_type, description)
        self.stats = stats  # e.g., {'attack': 10, 'defense': 5}

    def to_dict(self):
        """Convert the EquippableItem instance into a dictionary for JSON serialization."""
        item_data = super().to_dict()
        item_data["stats"] = self.stats
        return item_data

    @classmethod
    def from_dict(cls, data):
        """Recreate an EquippableItem instance from a dictionary."""
        return cls(data["name"], data["item_type"], data["stats"], data.get("description"))


class HealingPotion(Item):
    def __init__(self, name, healing_amount, description=None):
        super().__init__(name, "potion", description)
        self.healing_amount = int(healing_amount)  # Ensure healing_amount is an integer

    def to_dict(self):
        """Convert the HealingPotion instance to a dictionary."""
        item_data = super().to_dict()
        item_data['healing_amount'] = self.healing_amount
        return item_data

    @classmethod
    def from_dict(cls, data):
        """Recreate a HealingPotion instance from a dictionary."""
        return cls(data["name"], int(data["healing_amount"]), data.get("description"))


item_definitions = {
    "knights_sword": EquippableItem("Knight's sword", "weapon", {"attack": 2},
                                    "A sturdy sword used by knights. Increases base damage by 2x."),
    "bone_mingan_armor": EquippableItem("Bone Mingan Armor", "armor", {"defense": 2},
                                        "A strong armor made from the bones of mythical creatures. Increases health by 2x."),
    "healing_potion": Item("Health Potion", "potion", "Restores 50 health points."),
    "heirloom_sword": Item("Heirloom Sword", "quest", "A sturdy iron sword gifted to Subutai by his father."),
    "iron_altegin_armor": EquippableItem("Iron Altegin Armor", "armor", {"defense": 4},
                                         "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x."),
    "tengris_spirit": EquippableItem("Tengri's Spirit", "armor", {"defense": 24},
                                     "A mystical armor imbued with the spirit of Tengris. Increases health by 6x."),
    "whisperleaf": Item("Whisperleaf", "herb", "A mystical herb with healing properties."),
    "katana_sword": EquippableItem("Katana", "weapon", {"attack": 3},
                                   "A sharp and agile sword. Increases base damage by 3x."),
    "chinese_hook_sword": EquippableItem("Chinese Hook Sword", "weapon", {"attack": 3.4},
                                         "An exotic sword with a unique design. Increases base damage by 3.4x."),
    "afghan_charay_sword": EquippableItem("Afghan Charay Sword", "weapon", {"attack": 20},
                                          "A renowned sword famous for its craftsmanship. Increases base damage by 4x."),
    "elven_herbs": Item("Elven Herbs", "herb",
                        "A batch of Elven herbs, probably stolen from an elven caravan coming south from the Northern Boreal forests."),
    "laser_stone": Item("Laser Stone", "magical", "A mysterious stone with unknown powers."),
    "room_card": Item("Key Card", "key", "A key card, which door is used to open it?"),
    "task_item": Item("Notes", "note", "Come and find me at the square (if you already had, forget this note)"),
    "old_note": Item("Old Note", "note", "Go 314159 (maybe it can lead you somewhere hidden? PS: try it in your room)"),
    "another_note": Item("Another Note", "note",
                         "According to prophecy, only the warrior who gathers the best sword and the shield,\n the trash can king may be defeated."),
    "dungeon_key": Item("Dungeon Key", "key", "An old key"),
    "shield": Item("Shield", "armor", "Who on earth uses a trash can lid as a shield?"),
    "golden_garbage": Item("Golden Garbage", "treasure",
                           "The ultimate treasure the King of Trash Can is looking for,\nmaybe you can use it to lure the king out?"),
    "best_sword": Item("Salted Fish Sea Emperor", "weapon",
                       "Strongman who is waving me around\n-ho, ho, ho\n-When all the water flows into the sea,\n-The day all the stars go out,\n-When all things meet in the sea of primordial life,\n-Would you like to have a fight with me?"),
    "healroot": Item("Healroot", "herb", "Restores 70 health points."),
    "ore": Item("Ore", "material", "A chunk of raw metal ore; it might be useful for crafting."),
    "iron_sword": EquippableItem("Iron Sword", "weapon", {"attack": 10},
                                 "A sturdy iron sword."),
    "leather_armour": EquippableItem("Leather Armour", "armor", {"defense": 5},
                                     "A simple leather armor offering basic protection.")
}
