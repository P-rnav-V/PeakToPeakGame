from item_manager import Item, EquippableItem


class InventoryManager:
    def __init__(self, player, item_definitions):
        self.player = player
        self.item_definitions = item_definitions  # Store the item definitions

    def add_item(self, item_name, current_room=None):
        """Add an item to the player's inventory. If current_room is provided, remove it from the room."""

        # If the current room is provided (e.g., when picking up items from a room)
        if current_room is not None:
            # print(current_room['items'])
            item = next((i for i in current_room['items'] if i.name.lower() == item_name.lower()), None)
            if item:
                self.player.inventory.append(item)
                print(f"{item_name} has been added to inventory.")
                current_room['items'].remove(item)
                # print(f"{item_name} has been removed from the current room.")
                self.check_quest_updates(item)
            else:
                print(f"Cannot pick up this item because it does not exist in the current room.")
        else:
            # If current_room is None, assume we're adding the item directly to the inventory (e.g., quest reward)
            item = self.item_definitions.get(item_name)
            if item:
                self.player.inventory.append(item)
                print(f"Received {item_name} as a reward and added it to the inventory.")
            else:
                print(f"Item {item_name} not found in item definitions.")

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
                print(f"- {item.name} - {item.description}")
        else:
            print("Your inventory is empty.")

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

    def check_quest_updates(self, item):
        """
        This function checks if picking up an item matches any 'fetch' quest objectives
        and updates the progress of those objectives without directly changing quest status.
        """
        item_name_lower = item.name.lower()
        # print(f"Checking quest updates for item: {item_name_lower}")

        for quest in self.player.quests['active_quests']:
            for objective in quest.get('objectives', []):
                if objective['type'] == 'fetch':
                    objective_items = [i.lower() for i in objective.get('items', [])]
                    print(f"Checking against quest items: {objective_items}")

                    if item_name_lower in objective_items:
                        # Update the progress for the objective
                        objective['progress'] += 1
                        print(
                            f"Progress for quest '{quest['name']}': {objective['progress']}/{objective['amount']} items collected.")

                        # Just update progress, don't change status here
                        if objective['progress'] >= objective['amount']:
                            print(f"Objective for '{quest['name']}' is ready to hand in.")
                        else:
                            print(f"Objective still in progress for '{quest['name']}'.")

        # Save the player's updated quest progress
        self.player.save()
