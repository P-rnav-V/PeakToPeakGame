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
        print(f'{npc.name}: {dialogue['greeting']}')
        self.display_options(dialogue['options'], dialogue['branches'], player, npc, quest_manager)

    def display_options(self, options, branches, player, npc, quest_manager):
        visible_options = []
        visible_idx = 1

        # Loop through each dialogue option
        for option in options:
            if 'conditional' in option:
                # Extract the quest ID and the required state (inactive, active, complete)
                quest_id = option['conditional'].replace('_inactive', '').replace('_active', '').replace('_complete',
                                                                                                         '')
                quest_status = player.get_quest_status(
                    quest_id)  # Get the quest status using the method from player_manager

                # Debugging the conditionals
                print(f"Checking status for quest: {quest_id}")
                print(f"Quest status: {quest_status}")

                # Handle quest offer (inactive), quest in progress (active), and quest completion (complete)
                if 'inactive' in option['conditional'] and quest_status == 'inactive':
                    print(f"{visible_idx}. {option['text']}")
                    visible_options.append(option)
                    visible_idx += 1

                elif 'active' in option['conditional'] and quest_status == 'active':
                    print(f"{visible_idx}. {option['text']}")
                    visible_options.append(option)
                    visible_idx += 1

                elif 'complete' in option['conditional'] and quest_status == 'complete':
                    print(f"{visible_idx}. {option['text']}")
                    visible_options.append(option)
                    visible_idx += 1

            else:
                # Display the option if no condition is present
                print(f"{visible_idx}. {option['text']}")
                visible_options.append(option)
                visible_idx += 1

        # Wait for player input
        print()
        choice = input("\nChoose an option by typing the corresponding number: ")
        print()

        try:
            selected_option = visible_options[int(choice) - 1]  # Get the option by index
        except (IndexError, ValueError):
            print("Invalid choice. Please select a valid option.")
            return self.display_options(options, branches, player, npc, quest_manager)

        # Handle quest-related options
        if 'give_quest' in selected_option:
            quest_id = selected_option['give_quest']
            print(f"Activating quest with ID: {quest_id}")  # Now it’s safe to print quest_id
            quest_manager.activate_quest(quest_id, player)

        if 'complete_quest' in selected_option:
            quest_id = selected_option['complete_quest']
            print(f"Completing quest with ID: {quest_id}")  # Print the quest_id safely

            # Check if the quest is complete
            quest_complete = quest_manager.check_quest_objectives_met(quest_id)

            if quest_complete:
                quest_manager.complete_quest(quest_id, player)
                try:
                    print(f"{npc.name}: {selected_option['response']}")  # Print completion response
                except KeyError:
                    pass
                # Handle the 'next' branch transition if it exists
                if 'next' in selected_option:
                    next_branch = branches[selected_option['next']]
                    print(f"{npc.name}: {next_branch['response']}")  # Print the response from the next branch
                    return self.display_options(next_branch['options'], branches, player, npc,
                                                quest_manager)  # Proceed to next options
            else:
                print(f"{npc.name}: You haven't completed the objectives yet.")
            return

        # Print the response if it exists
        if 'response' in selected_option:
            print(f'{npc.name}: {selected_option["response"]}')

