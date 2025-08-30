from plugin_base import PluginBase
from game_manager import GameManager
import customtkinter as ctk

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Game Manager Plugin"
        self.description = "Plugin to manage supported games in the JSON file"
        self.version = "1.0.0"
        self.required_game_id = None  # Works with any game
        self.game_manager = GameManager()
        
        # Enhanced metadata
        self.game_type = "Management"
        self.download_link = "https://github.com/your-repo/game-manager-plugin"
        self.target_game = "All Games"
        
    def execute(self, *args, **kwargs):
        """Open the game manager GUI"""
        self.open_game_manager_gui()
        return True
        
    def validate(self) -> bool:
        """Validate if the plugin can run"""
        return True
        
    def open_game_manager_gui(self):
        """Open a GUI for managing supported games"""
        self.gui = GameManagerGUI(self.game_manager)
        self.gui.mainloop()


class GameManagerGUI(ctk.CTkToplevel):
    def __init__(self, game_manager):
        super().__init__()
        self.geometry("800x600")
        self.title("Game Manager")
        self.game_manager = game_manager
        
        self.setup_gui()
        self.refresh_games()
        
    def setup_gui(self):
        # Title
        title_label = ctk.CTkLabel(self, text="Supported Games Manager", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Games list frame
        list_frame = ctk.CTkFrame(self)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Games listbox
        self.games_list = ctk.CTkListbox(list_frame)
        self.games_list.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Add game frame
        add_frame = ctk.CTkFrame(self)
        add_frame.pack(fill="x", padx=10, pady=5)
        
        # Add game inputs
        input_frame = ctk.CTkFrame(add_frame)
        input_frame.pack(fill="x", padx=5, pady=5)
        
        # Name input
        name_frame = ctk.CTkFrame(input_frame)
        name_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(name_frame, text="Name:").pack(side="left", padx=5)
        self.name_entry = ctk.CTkEntry(name_frame)
        self.name_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # AppID input
        appid_frame = ctk.CTkFrame(input_frame)
        appid_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(appid_frame, text="AppID:").pack(side="left", padx=5)
        self.appid_entry = ctk.CTkEntry(appid_frame)
        self.appid_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Description input
        desc_frame = ctk.CTkFrame(input_frame)
        desc_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(desc_frame, text="Description:").pack(side="left", padx=5)
        self.desc_entry = ctk.CTkEntry(desc_frame)
        self.desc_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Buttons frame
        button_frame = ctk.CTkFrame(add_frame)
        button_frame.pack(fill="x", padx=5, pady=5)
        
        self.add_btn = ctk.CTkButton(
            button_frame,
            text="Add Game",
            command=self.add_game
        )
        self.add_btn.pack(side="left", padx=5)
        
        self.remove_btn = ctk.CTkButton(
            button_frame,
            text="Remove Selected",
            command=self.remove_game
        )
        self.remove_btn.pack(side="left", padx=5)
        
        self.refresh_btn = ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self.refresh_games
        )
        self.refresh_btn.pack(side="left", padx=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(self, text="Ready", font=("Arial", 10))
        self.status_label.pack(pady=5)
        
    def refresh_games(self):
        """Refresh the games list"""
        self.games_list.delete("all")
        games = self.game_manager.get_games()
        
        for game in games:
            display_text = f"{game['name']} (AppID: {game['appid']})"
            self.games_list.insert("end", display_text)
            
        self.status_label.configure(text=f"Loaded {len(games)} games")
        
    def add_game(self):
        """Add a new game"""
        name = self.name_entry.get().strip()
        appid_str = self.appid_entry.get().strip()
        description = self.desc_entry.get().strip()
        
        if not name or not appid_str:
            self.status_label.configure(text="Error: Name and AppID are required")
            return
            
        try:
            appid = int(appid_str)
        except ValueError:
            self.status_label.configure(text="Error: AppID must be a number")
            return
            
        if self.game_manager.add_game(name, appid, description=description):
            self.status_label.configure(text=f"Successfully added {name}")
            self.name_entry.delete(0, "end")
            self.appid_entry.delete(0, "end")
            self.desc_entry.delete(0, "end")
            self.refresh_games()
        else:
            self.status_label.configure(text=f"Error: Game with AppID {appid} already exists")
            
    def remove_game(self):
        """Remove selected game"""
        selection = self.games_list.curselection()
        if not selection:
            self.status_label.configure(text="Error: No game selected")
            return
            
        index = selection[0]
        games = self.game_manager.get_games()
        if 0 <= index < len(games):
            game = games[index]
            appid = game['appid']
            name = game['name']
            
            if self.game_manager.remove_game(appid):
                self.status_label.configure(text=f"Successfully removed {name}")
                self.refresh_games()
            else:
                self.status_label.configure(text=f"Error removing {name}")
        else:
            self.status_label.configure(text="Error: Invalid selection")
