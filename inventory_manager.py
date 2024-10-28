from item_manager import Item, EquippableItem

class InventoryManager:
    def __init__(self, player):
        self.player = player

    def add_item(self, item_name, current_room):
        print(item_name)
        print(current_room['items'])
        item = next((i for i in current_room['items'] if i.name.lower() == item_name.lower()), None)
        print(item)
        if item:
            self.player.inventory.append(item)
            print(f"{item_name} has been added to inventory.")

            current_room['items'].remove(item)
            print(f"{item_name} has been removed from the current room.")

            self.check_quest_updates(item)
        else:
            print(f"Cannot pick up this item because it does not exist in the current room.")

    def remove_item(self, item):
        """Removes an item from the player's inventory."""
        if item in self.player.inventory:
            self.player.inventory.remove(item)
            print(f"{item} removed from inventory.")
        else:
            print(f"{item} not found in inventory.")

    def check_inventory(self):
        """Displays the contents of the player's inventory."""
        if self.player.inventory:
            print("Your inventory contains:")
            for item in self.player.inventory:
                print(f"- {item.name}")
        else:
            print("Your inventory is empty.")

    def check_quest_updates(self, item):
        """Check if adding the item completes any quest objectives."""
        for quest in self.player.quests['active_quests']:
            for objective in quest.get('objectives', []):
                if objective['type'] == 'fetch' and item in objective['items']:
                    objective['progress'] += 1
                    print(
                        f"Progress for quest '{quest['name']}': {objective['progress']}/{objective['amount']} items collected."
                    )
                    if objective['progress'] >= objective['amount']:
                        print(f"Objective for '{quest['name']}' completed!")
        self.player.save()

    def has_items(self, required_items):
        return all(item in self.player.inventory for item in required_items)

    def has_conditions_to_unhide(self, items):
        if isinstance(items, str):
            return items in self.player.inventory
        elif isinstance(items, list):
            return all(items in self.player.inventory for item in items)
        return False

    def equip_item(self, item_name):
        """Equip an item from the player's inventory by its name."""

        item = next((i for i in self.player.inventory if i.name.lower() == item_name.lower()), None)
        print(item)

        if item and isinstance(item, EquippableItem):
            self.player.equip_item(item)
        else:
            print(f"{item_name} cannot be equipped or is not in the inventory.")

    def unequip_item(self, item_type):
        """Unequip an item (armor or weapon)."""
        self.player.unequip_item(item_type)