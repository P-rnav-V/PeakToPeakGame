import json, os


class DialogueManager:
    def __init__(self, dialogue_file):
        with open(dialogue_file, 'r', encoding='utf-8') as file:
            self.dialogue_data = json.load(file)
        self.history = []  # To keep track of visited branches

    def start_conversation(self, npc, player, quest_manager):
        # Get the dialogue for the specified NPC
        self.history = []
        dialogue_id = npc.dialogue_id
        dialogue = self.dialogue_data[dialogue_id]

        # Display the greeting
        print(dialogue['greeting'])
        self.display_options(dialogue['options'], dialogue['branches'], player, npc, quest_manager)

    def display_options(self, options, branches, player, npc, quest_manager):
        # Display numbered dialogue options
        for idx, option in enumerate(options):
            print(f"{idx + 1}. {option['text']}")

        # Wait for player input
        choice = input("\nChoose an option by typing the corresponding number: ")

        try:
            selected_option = options[int(choice) - 1]  # Get the option by index
        except (IndexError, ValueError):
            print("Invalid choice. Please select a valid option.")
            return self.display_options(options, branches, player, npc, quest_manager)

        # Print the response if it exists
        if 'response' in selected_option:
            print(f'{npc.name}: {selected_option["response"]}')

        # Handle quest activation if this option gives a quest
        if 'give_quest' in selected_option:
            quest_id = selected_option['give_quest']
            print(f"Activating quest: {quest_manager.quests[quest_id]['name']}")
            quest_manager.activate_quest(quest_id)

        # Handle special cases (farewell, goback)
        if 'farewell' in selected_option and selected_option['farewell']:
            return  # End the conversation

        if 'goback' in selected_option and selected_option['goback']:
            if self.history:
                previous_options, previous_branches = self.history.pop()
                return self.display_options(previous_options, previous_branches, player, npc, quest_manager)
            else:
                print("No previous options to go back to.")
                return self.display_options(options, branches, player, npc, quest_manager)

        # If there's a 'next' branch, go to it
        if 'next' in selected_option:
            # Push the current options and branches to the history stack before moving forward
            self.history.append((options, branches))
            next_branch = branches[selected_option['next']]
            self.display_options(next_branch['options'], branches, player, npc, quest_manager)
        else:
            # Continue the current branch unless 'farewell' or 'goback' were triggered
            self.display_options(options, branches, player, npc, quest_manager)
