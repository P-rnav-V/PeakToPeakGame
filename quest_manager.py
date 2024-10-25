import json


class QuestManager:
    def __init__(self, player_data_path, quest_data_path):
        self.player_data_path = player_data_path
        self.quest_data_path = quest_data_path

        self.player_data = self.load_player_data()
        self.quests = self.load_quest_data()

    def load_player_data(self):
        with open(self.player_data_path, 'r') as file:
            return json.load(file)

    def load_quest_data(self):
        with open(self.quest_data_path, 'r') as file:
            return json.load(file)

    def save_player_data(self):
        with open(self.player_data_path, 'w') as file:
            json.dump(self.player_data, file, indent=4)

    def activate_quest(self, quest_id):
        if quest_id not in self.player_data['quests']['active_quests']:
            self.player_data['quests']['active_quests'].append(quest_id)
            self.quests[quest_id]["status"] = "in_progress"
            self.save_player_data()

    def complete_quest(self, quest_id):
        if quest_id in self.player_data['quests']['active_quests']:
            self.player_data['quests']['active_quests'].remove(quest_id)
            self.player_data['quests']['completed_quests'].append("completed")

            rewards = self.quests[quest_id]["rewards"]
            self.grant_rewards(rewards)

            self.quests[quest_id]["status"] = "completed"

            self.save_player_data()

    def grant_rewards(self, rewards):
        self.player_data['gold'] += rewards.get('gold', 0)

        if 'items' in rewards:
            self.player_data['inventory'].extend(rewards['items'])

        self.save_player_data()
