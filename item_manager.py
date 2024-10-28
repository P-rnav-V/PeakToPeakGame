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


item_definitions = {
    "iron_sword": EquippableItem("Iron Sword", "weapon", {"attack": 10}, "A sturdy iron sword."),
    "leather_armour": EquippableItem("Leather Armour", "armor", {"defense": 5}, "A simple leather armor."),
    "healing_potion": Item("Health Potion", "potion", "Restores 50 health points."),
    "heirloom_sword": EquippableItem("Heirloom Sword", "weapon", {"attack": 15},
                                     "A family heirloom sword, sharp and deadly."),
    "bone_mingan_armor": EquippableItem("Bone Mingan Armor", "armor", {"defense": 8},
                                        "Armor made from the bones of Mingan."),
    "whisperleaf": Item("Whisperleaf", "herb", "A mystical herb with healing properties."),
    "laser_stone": Item("Laser Stone", "magical", "A mysterious stone with unknown powers.")
}
