import json
from npc import NPC


class Dialogue:

    def __init__(self, file):
        with open(file, encoding="utf-8") as f:
            self.data = json.load(f)

    def load_dialogue(self, npc_dict, npc_id):
        """
        Loads the desired NPC's dialogue based on the dialogue_id and returns it into a dictionary.

        Args:
            npc_dict: dictionary of NPCs (data from npc_manager)
            npc_id: string that contains the desired NPC's ID

        Returns:
            dictionary containing the relevant dialogue
        """
        try:
            dialogue_id = npc_dict[npc_id]['dialogue_id']
            return self.data[dialogue_id]
        except KeyError:
            print("No dialogue with that ID")

    def handle_npc_dialogue(self, dialogue, branch="greeting"):
        if dialogue is None:
            print("Invalid dialogue loaded")
            return

        current_dialogue = dialogue
        previous_dialogue_branch = None

        while True:
            if branch == "greeting":
                print(current_dialogue[branch])
                print()
                response = dict(enumerate(current_dialogue['options'], 1))
            else:
                response = dict(enumerate(current_dialogue["branches"][branch]["options"], 1))

            for index, option in response.items():
                print(f"\t{index} - {option['text']}")

            print()

            try:

                user_choice = int(input("What would you like to say? "))

                if user_choice in response:
                    print(response[user_choice]['text'])

                    if 'response' in response[user_choice]:
                        print(response[user_choice]['response'])

                    if 'next' in response[user_choice]:
                        previous_dialogue_branch = branch
                        branch = response[user_choice]['next']

                    elif 'farewell' in response[user_choice]:
                        return

                    elif 'goback' in response[user_choice]:
                        if previous_dialogue_branch:
                            branch = previous_dialogue_branch
                            previous_dialogue_branch = None
                        else:
                            print("You can't go back further")
                else:
                    print("Invalid choice, please try again.")
            except ValueError:
                print("Please enter a number.")



if __name__ == '__main__':
    npc_manager = NPC('assets/npcs.json')
    dialogue_manager = Dialogue('assets/dialogue.json')

    kirill_dialogue = dialogue_manager.load_dialogue(npc_manager.data, "npc_kirill_001")
    dialogue_manager.handle_npc_dialogue(kirill_dialogue)
