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
        visible_options = []
        visible_idx = 1
        # Display numbered dialogue options
        for option in options:
            if 'conditional' in option:
                quest_id = option['conditional'].replace('_inactive', '').replace('_active', '').replace('_complete',
                                                                                                         '')

                # Debugging print to check quest status
                print(f"DEBUG: Checking condition for quest {quest_id}")

                # Show the quest offer (inactive) if the quest isn't active or completed
                if 'inactive' in option['conditional']:
                    if quest_id not in player.quests['active_quests'] and quest_id not in player.quests[
                        'completed_quests']:
                        print(f"{visible_idx}. {option['text']}")
                        visible_options.append(option)
                        visible_idx += 1
                    else:
                        continue  # Skip this option if the quest is already active or completed

                # Show the quest completion (active) if the quest is ongoing
                elif 'active' in option['conditional']:
                    if quest_id in player.quests['active_quests'] and not quest_manager.check_quest_objectives_met(
                            quest_id):
                        print(f"{visible_idx}. {option['text']}")
                        visible_options.append(option)
                        visible_idx += 1
                    else:
                        continue  # Skip this option if the quest is not active

                # Show post-completion dialogue if the quest is completed
                elif 'complete' in option['conditional'] and quest_id not in player.quests['completed_quests']:
                    if quest_manager.check_quest_objectives_met(quest_id):
                        print(f"{visible_idx}. {option['text']}")
                        visible_options.append(option)
                        visible_idx += 1


            else:
                # Display the option if no condition is present
                print(f"{visible_idx}. {option['text']}")
                visible_options.append(option)
                visible_idx += 1

        # Wait for player input
        choice = input("\nChoose an option by typing the corresponding number: ")

        try:
            selected_option = visible_options[int(choice) - 1]  # Get the option by index
        except (IndexError, ValueError):
            print("Invalid choice. Please select a valid option.")
            return self.display_options(options, branches, player, npc, quest_manager)

            # Handle quest-related options
        if 'give_quest' in selected_option:
            quest_id = selected_option['give_quest']
            print(f"DEBUG: Activating quest: {quest_id}")
            quest_manager.activate_quest(quest_id, player)

        if 'complete_quest' in selected_option:
            quest_id = selected_option['complete_quest']
            print(f"DEBUG: Attempting to complete quest {quest_id}")

            # Check if the quest is complete
            quest_complete = quest_manager.check_quest_objectives_met(quest_id)
            print(f"DEBUG: Is quest {quest_id} complete? {quest_complete}")

            if quest_complete:
                print(f"DEBUG: Quest {quest_id} is complete. Completing quest now...")
                quest_manager.complete_quest(quest_id, player)
                try:
                    print(f"{npc.name}: {selected_option['response']}")  # Print completion response
                except KeyError:
                    pass
                # Handle the 'next' branch transition if it exists
                if 'next' in selected_option:
                    print(f"DEBUG: Moving to next branch: {selected_option['next']}")
                    next_branch = branches[selected_option['next']]
                    print(f"{npc.name}: {next_branch['response']}")  # Print the response from the next branch
                    return self.display_options(next_branch['options'], branches, player, npc,
                                                quest_manager)  # Proceed to next options
            else:
                print(f"DEBUG: Quest {quest_id} is not yet complete.")
                print(f"{npc.name}: You haven't completed the objectives yet.")
            return

        # Print the response if it exists
        if 'response' in selected_option:
            print(f'{npc.name}: {selected_option["response"]}')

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
            print(f"{npc.name}: {next_branch['response']}")
            if 'options' in next_branch:
                return self.display_options(next_branch['options'], branches, player, npc, quest_manager)
            else:
                print("DEBUG: No further options, ending dialogue.")
                return
        else:
            # Continue the current branch unless 'farewell' or 'goback' were triggered
            self.display_options(options, branches, player, npc, quest_manager)
