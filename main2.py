# import sys, os, time
#
# from inventory import loaded_items
# from map import Map
# from quest_manager import QuestManager
# from player import Player
# from dialogue import Dialogue
# from npc import NPC
#
# map_data = Map('assets/maps/mapSouth.json')
# player = Player('assets/player_data.json')
# dialogue_manager = Dialogue('assets/dialogue.json')
# npc_manager = NPC('assets/npcs.json')
# quest_manager = QuestManager('assets/player_data.json', 'assets/quests.json')
#
# possible_directions = ['north', 'south', 'east', 'west', 'in', 'out']
#
#
# def clear_console():
#     os.system('cls' if os.name == 'nt' else 'clear')
#
#
# def show_menu():
#     """
#     Display the game menu and prompt the player for an input
#
#     The player can currently choose to move, check their inventory, view stats or quit the game.
#     @return: str or None - keyword that corresponds to what the player chose to do.
#     """
#     map_data.display_current_location(player.location)
#
#     print('-' * 30)
#     player_input = input(
#         "What would you like to do? (e.g., 'go north', 'inventory', 'stats', 'quit')\n\n").strip().lower()
#     if any(player_input.startswith(word) for word in ['go', 'move', 'walk']):
#         handle_move(player_input)
#     elif player_input in possible_directions:
#         handle_move(f"go {player_input}")
#     elif player_input in ["inventory", "inv", "show inventory"]:
#         handle_inventory()
#     elif player_input.startswith("talk to"):
#         print("calling the talk to function")
#         handle_talk_to(player_input)
#     elif player_input.startswith("pick up"):
#         handle_pickup(player_input)
#     elif player_input.startswith("equip"):
#         handle_equip(player_input)
#     elif player_input in ["stats", "view stats", "view", "stat"]:
#         handle_stats()
#     elif player_input in ["quit", "exit", "q"]:
#         handle_quit()
#     else:
#         print("Unrecognised command, please try again.")
#         time.sleep(1)
#
#     clear_console()
#
#
# def main():
#     """
#     Main Function that runs the game loop.
#
#     Currently, this function:
#     1. Displays the player's current location.
#     2. Takes input from the player to move in a direction.
#     3. Checks if the input is valid, and updates the player's location based on that.
#     4. Displays the updated location after a valid move.
#
#     @todo update this documentation, I've since implemented a while loop and edge cases
#     """
#
#     quest_manager.complete_quest('quest_bounty_001')
#
#     print("Active Quests:", quest_manager.player_data['quests']['active_quests'])
#     print("Completed Quests:", quest_manager.player_data['quests']['completed_quests'])
#     print("Player Gold:", quest_manager.player_data['gold'])
#     print("Player Inventory:", quest_manager.player_data['inventory'])
#
#
#
#     # while True:
#     #     show_menu()
#
#
# def handle_move(player_input):
#     split_input = player_input.split(" ")
#     if len(split_input) > 1:  # checking if a direction is provided
#         direction = split_input[1].strip()
#         if map_data.is_valid_direction(player.location, direction):
#             if map_data.is_map_exit(player.location, direction):
#                 new_map = map_data.get_new_map(player.location, direction)
#                 map_data.load_map(new_map[0])
#                 player.update_location(new_map[1])
#             else:
#                 new_location = map_data.get_new_location(player.location, direction)
#                 player.update_location(new_location)
#             print(f"\nWalking {direction}...")
#             time.sleep(.5)
#         else:
#             print("\nInvalid direction, please try again!.")
#             time.sleep(1)
#     else:
#         print("\nPlease specify a direction. (e.g., 'go north').")
#         time.sleep(1)
#
#
# def handle_talk_to(player_input):
#     parsed_input = player_input.replace("talk to", '').strip()
#     print(parsed_input)
#     if parsed_input == "":
#         print("Please specify which NPC you want to talk to.")
#     else:
#         dialogue = dialogue_manager.load_dialogue(npc_manager.data, npc_manager.get_npc_id_from_name(parsed_input))
#         dialogue_manager.handle_npc_dialogue(dialogue)
#
#
# def handle_inventory():
#     armour = player.armour
#     weapon = player.weapon
#     print("Player's Inventory:")
#     for item in player.inventory:
#         print(f"- {item.name}: {item.description}")
#
#     if armour != "":
#         print(f"Armour: {armour.name}")
#     if weapon != "":
#         print(f"Weapon: {weapon.name}")
#
#     input("\nPress Enter to continue...")
#     pass
#
#
# def handle_pickup(player_input):
#     split_input = player_input.split(" ", 2)
#     if len(split_input) < 3:
#         print("Please specify an item to pick up. (e.g. 'pick up health_potion')")
#         time.sleep(1)
#         return
#
#     desired_item = split_input[2].strip().lower()
#     current_location = map_data.map_data[player.location]
#
#     if 'items' in current_location and current_location['items']:
#         for item_id in current_location['items']:
#             item = loaded_items[item_id]
#             if item.name.lower() == desired_item:
#                 player.pickup_item(item)
#                 current_location['items'].remove(item_id)
#                 print(f"You've picked up {item.name}!")
#                 time.sleep(1)
#                 return
#
#     print(f"No item named: '{desired_item}' found at this location.")
#     time.sleep(1)
#
#
# def handle_equip(player_input):
#     split_input = player_input.split(" ", 1)
#     if len(split_input) < 2:
#         print("Please specify a piece of equipment to equip.")
#         time.sleep(1)
#         return
#
#     desired_item = split_input[1].strip().lower()
#     player.equip_item(desired_item)
#
#
# def handle_stats():
#     print("Stats are not yet implemented.")
#     time.sleep(1)
#     pass
#
#
# def handle_quit():
#     print("Thanks for playing!")
#     time.sleep(1)
#     sys.exit()
#
#
# if __name__ == '__main__':
#     """
#     If the script is being run directly, start the game by calling the main() function.
#     """
#     main()
