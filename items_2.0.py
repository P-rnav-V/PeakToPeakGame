# #<<<<<<< HEAD
# heirloom_sword = {
#     "id": "heirloom_sword",
#     "name": "heirloom sword",
#     "type": "weapon",
#     "description": "A sturdy iron sword gifted to Subutai by his father.",
#     "damage": 10,
#     "value": 50
# }
#
# elven_herbs = {
#     "id": "elven_herbs",
#     "name": "Batch of Elven Herbs",
#     "type": "herbs",
#     "description": "A batch of Elven herbs, probably stolen from an elven caravan coming south from the Northern Boreal forests.",
#     "value": 100
# },
# laser_stone = {
#     "id": "laser_stone",
#     "name": "Laser Stone",
#     "type": "stones",
#     "description": "A mythical laser to create stronger weapons.",
#     "value": 100
# },
# whisper_leaf = {
#     "id": "whisper_leaf",
#     "name": "Whisper Leaf",
#     "type": "herbs",
#     "description": "Strange Leaves that have mythical properties.",
#     "value": 30
# },
# heelroot = {
#     "id": "heelroot",
#     "name": "heelroot",
#     "type": "herbs",
#     "description": "A wild herb used for making healing potions.",
#     "value": 30
# },
# ore = {
#     "id": "ore",
#     "name": "ore",
#     "type": "rocks",
#     "description": "A type of rock that gives rare metals when processed.",
#     "value": 40
# }
# #=======
# #north_village_items = {}
# #east_village_items = {}
# #west_village_items = {}
# #south_village_items = {}
#
# #cell_key = {
#     #"id": "cell_key",
#     #"name": "Cell key",
#     #"type": "tool",
#     #"description": "An old rusty key that can open Borte's cell.",
#     #"damage": 0,
#     #"value": 30
# #}
#
#
# #>>>>>>> 422ecab1d3c82018dcfea607fa5db729868ecd83
# healing_potion= {
#     "id": "healing_potion",
#     "name": "Healing Potion",
#     "type": "consumable",
#     "description": "An elven healing potion with remarkable regeneration properties.",
#     "healing": 20,
#     "value": 10
# },
#
# #<<<<<<< HEAD
# #item_004 = {
#     #"id" : "item_004"
#     #"name": "Silver Sword"
#     #"description": "A silver blade perfect for destroying unworldly creatures."
#     #"dama"type": "weaponM"
#     #ge": 10,
#     #"value": 50
# #}
#
#
#
#
#
# armors =[
#         {
#         "id": "bone_mingan_armor",
#         "name": "Bone Mingan Armour",
#         "type": "armor",
#         "description": "A strong armor made from the bones of mythical creatures. Increases health by 2x.",
#         "multiplier": 2,
#         "value": 50
#     },
#         {
#         "id": "iron_altegin_armor",
#         "name": "Iron Altegin Armour",
#         "type": "armor",
#         "description": "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x.",
#         "multiplier": 4,
#         "value": 100
#     },
#         {
#         "id": "tengris_spirit",
#         "name": "Tengris Spirit",
#         "type": "armor",
#         "description": "A mystical armor imbued with the spirit of Tengris. Increases health by 6x.",
#         "multiplier": 6,
#         "value": 200
#     }
# ]
# swords = [
#     {
#         "id": "knights_sword",
#         "name": "Knight's Sword",
#         "type": "weapon",
#         "description": "A sturdy sword used by knights. Increases base damage by 2x.",
#         "multiplier": 2,
#         "value": 100  # Example value for trading
#     },
#     {
#         "id": "katana_sword",
#         "name": "Katana",
#         "type": "weapon",
#         "description": "A sharp and agile sword. Increases base damage by 3x.",
#         "multiplier": 3,
#       "value": 150  # Example value for trading
#     },
#     {
#         "id": "chinese_hook_sword",
#         "name": "Chinese Hook Sword",
#         "type": "weapon",
#         "description": "An exotic sword with a unique design. Increases base damage by 3.4x.",
#         "multiplier": 3.4,
#         "value": 200  # Example value for trading
#     },
#     {
#         "id": "afghan_charay_sword",
#         "name": "Afghan Charay Sword",
#         "type": "weapon",
#         "description": "A renowned sword famous for its craftsmanship. Increases base damage by 4x.",
#         "multiplier": 4,
#         "value": 250  # Example value for trading
#     }
#
# ]
item_definitions = {
    "knights_sword": EquippableItem("Knight's sword", "weapon", {"attack": 2}, "A sturdy sword used by knights. Increases base damage by 2x."),
    "bone_mingan_armor": EquippableItem("Bone Mingan Armor", "armor", {"defense": 2}, "A strong armor made from the bones of mythical creatures. Increases health by 2x."),
    "healing_potion": Item("Health Potion", "potion", "Restores 50 health points."),
    "heirloom_sword": Item("Heirloom Sword", "quest", "A sturdy iron sword gifted to Subutai by his father."),
    "iron_altegin_armor": EquippableItem("Iron Altegin Armor", "armor", {"defense": 4}, "A heavy iron armor forged by the Altegin blacksmiths. Increases health by 4x."),
    "tengris_spirit": EquippableItem("Tengri's Spirit", "armor", {"defense": 6}, "A mystical armor imbued with the spirit of Tengris. Increases health by 6x."),
    "whisperleaf": Item("Whisperleaf", "herb", "A mystical herb with healing properties."),
    "laser_stone": Item("Laser Stone", "magical", "A mysterious stone with unknown powers."),
    "katana_sword": EquippableItem("Katana", "weapon", {"attack": 3}, "A sharp and agile sword. Increases base damage by 3x."),
    "chinese_hook_sword": EquippableItem("Chinese Hook Sword", "weapon", {"attack": 3.4}, "An exotic sword with a unique design. Increases base damage by 3.4x."),
    "afghan_charay_sword": EquippableItem("Afghan Charay Sword", "weapon", {"attack": 4}, "A renowned sword famous for its craftsmanship. Increases base damage by 4x."),
    "elven_herbs": Item("Elven Herbs", "herb", "A batch of Elven herbs, probably stolen from an elven caravan coming south from the Northern Boreal forests."),
    }



#=======
#item_004 = {
    #"id" : "item_004"
    #"name": "Silver Sword"
    #"type": "weaponM"
    #"description": "A silver blade perfect for destroying unworldly creatures."
    #"damage": 10,
    #"value": 50
#}
  
#item_list = {
    #"Iron Sword": item_001,
    #"Steel Armour": item_002,
    #"Healing Potion": item_003,
    #"Silver Sword": item_004
#}
#>>>>>>> 422ecab1d3c82018dcfea607fa5db729868ecd83

