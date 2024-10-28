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
    "iron_sword": EquippableItem("Iron Sword", "weapon", {"attack": 10}, "A sturdy iron sword."),
    "leather_armour": EquippableItem("Leather Armour", "armor", {"defense": 5}, "A simple leather armor."),
    "healing_potion": HealingPotion("Health Potion", 50, "Restores 50 health points."),
    "heirloom_sword": EquippableItem("Heirloom Sword", "weapon", {"attack": 15},
                                     "A family heirloom sword, sharp and deadly."),
    "bone_mingan_armor": EquippableItem("Bone Mingan Armor", "armor", {"defense": 8},
                                        "Armor made from the bones of Mingan."),
    "whisperleaf": Item("Whisperleaf", "herb", "A mystical herb with healing properties."),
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
                       "Strongman who is waving me around\n-ho, ho, ho\n-When all the water flows into the sea,\n-The day all the stars go out,\n-When all things meet in the sea of primordial life,\n-Would you like to have a fight with me?")

}
