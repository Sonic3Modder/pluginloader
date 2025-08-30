import json
import os
from typing import Dict, List, Optional

class GameManager:
    def __init__(self, json_file="supported_games.json"):
        self.json_file = json_file
        self.games = {}
        self.load_games()
    
    def load_games(self) -> Dict:
        """Load games from JSON file"""
        try:
            if os.path.exists(self.json_file):
                with open(self.json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.games = data.get('games', {})
            else:
                # Create default structure if file doesn't exist
                self.games = []
                self.save_games()
        except Exception as e:
            print(f"Error loading games from {self.json_file}: {e}")
            self.games = []
        return self.games
    
    def save_games(self) -> bool:
        """Save games to JSON file"""
        try:
            data = {"games": self.games}
            with open(self.json_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving games to {self.json_file}: {e}")
            return False
    
    def get_games(self) -> List[Dict]:
        """Get all supported games"""
        return self.games
    
    def get_game_by_appid(self, appid: int) -> Optional[Dict]:
        """Get a specific game by its AppID"""
        for game in self.games:
            if game.get('appid') == appid:
                return game
        return None
    
    def add_game(self, name: str, appid: int, launcher: str = "steam", 
                 vdf_number: Optional[int] = None, description: str = "",
                 nexus_mod_loader_link: str = "", file_extensions: List[str] = None) -> bool:
        """Add a new game to the supported list"""
        if vdf_number is None:
            vdf_number = appid
        
        if file_extensions is None:
            file_extensions = []
        
        # Check if game already exists
        if self.get_game_by_appid(appid):
            print(f"Game with AppID {appid} already exists")
            return False
        
        new_game = {
            "name": name,
            "appid": appid,
            "launcher": launcher,
            "vdf_number": vdf_number,
            "description": description or name,
            "nexus_mod_loader_link": nexus_mod_loader_link,
            "file_extensions": file_extensions
        }
        
        self.games.append(new_game)
        return self.save_games()
    
    def remove_game(self, appid: int) -> bool:
        """Remove a game from the supported list"""
        for i, game in enumerate(self.games):
            if game.get('appid') == appid:
                del self.games[i]
                return self.save_games()
        return False
    
    def update_game(self, appid: int, **kwargs) -> bool:
        """Update an existing game's properties"""
        game = self.get_game_by_appid(appid)
        if not game:
            return False
        
        for key, value in kwargs.items():
            if key in game:
                game[key] = value
        
        return self.save_games()
    
    def get_installed_games(self, installed_games: Dict[int, str]) -> List[Dict]:
        """Filter supported games to only show installed ones"""
        installed_supported = []
        for game in self.games:
            appid = game.get('appid')
            if appid in installed_games:
                game_copy = game.copy()
                game_copy['installed_path'] = installed_games[appid]
                installed_supported.append(game_copy)
        return installed_supported
