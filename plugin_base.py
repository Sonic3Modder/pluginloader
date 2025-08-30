from abc import ABC, abstractmethod
from game_manager import GameManager

class PluginBase(ABC):
    def __init__(self):
        self.name = "Base Plugin"
        self.description = "Base plugin class"
        self.version = "1.0.0"
        self.required_game_id = None  # Steam AppID
        self.game_path = None
        self.game_manager = GameManager()  # Give plugins access to game manager
        
        # Additional plugin metadata
        self.game_type = None  # Type of game this plugin works with (e.g., "FPS", "RPG", "Strategy")
        self.download_link = None  # URL where the plugin can be downloaded
        self.target_game = None  # Specific game name this plugin targets

    @abstractmethod
    def execute(self, *args, **kwargs):
        """Execute the plugin's main functionality"""
        pass

    def validate(self) -> bool:
        """Validate if the plugin can run with the current game"""
        if self.required_game_id is None:
            return True  # Plugin works with any game
        return True  # Default validation passes