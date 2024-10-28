import json


class DialogueManager:
    def __init__(self, dialogue_file):
        # Load the dialogue data from the provided JSON file
        with open(dialogue_file, 'r', encoding='utf-8') as file:
            self.dialogue_data = json.load(file)

    def get_npc_dialogue(self, npc_name):
        """Fetch the dialogue for a given NPC by name."""
        return self.dialogue_data.get(f"dialogue_{npc_name}", None)

    def start_conversation(self, dialogue_id, player, quest_manager, game_manager):
        """Starts a conversation based on the given dialogue ID."""
        npc_dialogue = self.dialogue_data.get(dialogue_id)

        if not npc_dialogue:
            print(f"No dialogue found for '{dialogue_id}'.")
            return

        # Print the NPC greeting and start the conversation loop
        print(f"{npc_dialogue['greeting']}")

        # Assuming npc_id is part of dialogue_id or you have a way to associate the NPC
        npc_id = game_manager.get_npc_by_dialogue_id(dialogue_id)


        # Update quest progress related to 'talk' objectives
        quest_manager.update_quest_on_talk(npc_id, player)

        # Proceed with the conversation loop
        self.dialogue_loop(npc_dialogue['options'], npc_dialogue.get('branches', {}), player, quest_manager)

    def dialogue_loop(self, options, branches, player, quest_manager):
        """Keep showing dialogue options until a farewell option is chosen."""
        while True:
            visible_options = []
            visible_idx = 1

            # Loop through each dialogue option
            for option in options:
                if 'conditional' in option:
                    quest_id, status = self.parse_conditional(option['conditional'])
                    quest_status = player.get_quest_status(quest_id)

                    # If the player's quest status doesn't match the condition, skip the option
                    if quest_status != status:
                        continue

                # Display the option
                print(f"{visible_idx}. {option['text']}")
                visible_options.append(option)
                visible_idx += 1

            # Wait for player input
            choice = input("\nChoose an option by typing the corresponding number: ")

            try:
                selected_option = visible_options[int(choice) - 1]  # Get the selected option by index
            except (IndexError, ValueError):
                print("Invalid choice. Please select a valid option.")
                continue  # Re-display options if input is invalid

            # Handle give_quest if the option has it
            if 'give_quest' in selected_option:
                quest_id = selected_option['give_quest']
                self.give_quest(quest_id, player, quest_manager)

            # Handle complete_quest if the option has it
            if 'complete_quest' in selected_option:
                quest_id = selected_option['complete_quest']
                self.complete_quest(quest_id, player, quest_manager)

            # Print the response if it exists
            if 'response' in selected_option:
                print(f"\n{selected_option['response']}")

            # Handle the 'next' field if it exists (move to a new branch)
            if 'next' in selected_option:
                next_branch = branches.get(selected_option['next'])

                if next_branch:
                    # Check if 'options' exists in the next branch
                    options = next_branch.get('options')
                    if options:
                        # Print any response in the branch before showing options
                        if "response" in next_branch:
                            print(f"\n{next_branch['response']}")
                        continue  # Continue the loop with new options
                    else:
                        # No options in the next branch, print a final message and break
                        if 'complete_quest' in next_branch:
                            quest_id = next_branch['complete_quest']
                            self.complete_quest(quest_id, player, quest_manager)
                        print(f"\n{next_branch.get('response', 'No further dialogue options.')}")

                        break
                else:
                    print("Dialogue branch not found.")
                    break

            # Handle 'farewell' if present
            if selected_option.get('farewell', False):
                print("--- END DIALOG ---")
                break  # Exit the loop and end the conversation

    def parse_conditional(self, conditional):
        """Parse the conditional into quest_id and status ('inactive', 'active', 'complete')."""
        if '_inactive' in conditional:
            return conditional.replace('_inactive', ''), 'inactive'
        elif '_active' in conditional:
            return conditional.replace('_active', ''), 'active'
        elif '_complete' in conditional:
            return conditional.replace('_complete', ''), 'complete'
        return None, None  # If no conditional is found

    def give_quest(self, quest_id, player, quest_manager):
        """Gives a quest to the player."""
        # Check if the player already has the quest
        if player.has_active_quest(quest_id, quest_manager):
            print(f"Quest '{quest_id}' is already active.")
        else:
            # Activate the quest for the player
            player.activate_quest(quest_id, quest_manager)
            print(f"Quest '{quest_id}' has been added to your quest log.")

    def complete_quest(self, quest_id, player, quest_manager):
        """Completes a quest for the player if they meet the requirements."""
        # Check if the player has the quest and meets the requirements
        if player.has_active_quest(quest_id, quest_manager):
            if player.check_quest_completion(quest_id):
                # Complete the quest and move it to completed quests
                quest_manager.complete_quest(quest_id, player)
                print(f"Quest '{quest_id}' has been completed!")
            else:
                print(f"You haven't completed the objectives for quest '{quest_id}' yet.")
        else:
            print(f"Quest '{quest_id}' is not active.")
