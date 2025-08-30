from plugin_base import PluginBase
import json
import os

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "JSON Writer Plugin"
        self.description = "Demonstrates writing complex data to JSON files"
        self.version = "1.0.0"
        self.required_game_id = None  # Works with any game
        
        # Enhanced metadata
        self.game_type = "Data Management"
        self.download_link = "https://github.com/your-repo/json-writer-plugin"
        self.target_game = "All Games"
        
    def execute(self, *args, **kwargs):
        """Demonstrate writing to JSON files"""
        print(f"Running {self.name} v{self.version}")
        
        # Example 1: Add multiple games to the supported list
        games_to_add = [
            {
                "name": "Cyberpunk 2077",
                "appid": 1091500,
                "description": "Cyberpunk 2077 - Open World RPG"
            },
            {
                "name": "Red Dead Redemption 2",
                "appid": 1174180,
                "description": "Red Dead Redemption 2 - Western Action Adventure"
            },
            {
                "name": "Elden Ring",
                "appid": 1245620,
                "description": "Elden Ring - Action RPG"
            }
        ]
        
        added_count = 0
        for game in games_to_add:
            success = self.game_manager.add_game(
                name=game["name"],
                appid=game["appid"],
                description=game["description"]
            )
            if success:
                added_count += 1
                print(f"Added {game['name']} to supported games")
            else:
                print(f"Failed to add {game['name']} (might already exist)")
        
        # Example 2: Create a custom JSON file for plugin data
        plugin_data = {
            "plugin_info": {
                "name": self.name,
                "version": self.version,
                "description": self.description,
                "game_type": self.game_type,
                "download_link": self.download_link,
                "target_game": self.target_game
            },
            "execution_data": {
                "games_added": added_count,
                "total_games_in_list": len(self.game_manager.get_games()),
                "game_path": self.game_path
            }
        }
        
        # Write to a custom JSON file
        try:
            with open("plugin_execution_log.json", "w") as f:
                json.dump(plugin_data, f, indent=2)
            print(f"Execution log written to plugin_execution_log.json")
        except Exception as e:
            print(f"Error writing execution log: {e}")
        
        print(f"Successfully added {added_count} new games to supported list")
        return True
        
    def validate(self) -> bool:
        """Validate if the plugin can run"""
        return True

