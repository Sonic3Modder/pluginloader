from plugin_base import PluginBase
import json
import os
import webbrowser
import customtkinter as ctk
from CTkListbox import CTkListbox
from urllib.parse import urlparse, parse_qs

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Nexus Mods Integration"
        self.description = "Plugin for managing Nexus Mods downloads and installations"
        self.version = "1.0.0"
        self.required_game_id = None  # Works with any game
        
        # Enhanced metadata
        self.game_type = "Mod Management"
        self.download_link = "https://github.com/your-repo/nexus-mods-plugin"
        self.target_game = "All Games"
        
        # Nexus Mods configuration
        self.nexus_base_url = "https://www.nexusmods.com"
        self.mod_data_file = "nexus_mods_data.json"
        
    def execute(self, *args, **kwargs):
        """Open Nexus Mods integration GUI"""
        print(f"Running {self.name} v{self.version}")
        self.open_nexus_gui()
        return True
        
    def validate(self) -> bool:
        """Validate if the plugin can run"""
        return True
        
    def open_nexus_gui(self):
        """Open the Nexus Mods GUI"""
        self.gui = NexusModsGUI(self)
        self.gui.mainloop()
        
    def get_game_nexus_url(self, game_name):
        """Get the Nexus Mods URL for a specific game"""
        # Map game names to Nexus Mods game IDs
        game_mapping = {
            "Skyrim": "skyrim",
            "Fallout 4": "fallout4", 
            "Witcher 3": "witcher3",
            "Cyberpunk 2077": "cyberpunk2077",
            "Red Dead Redemption 2": "reddeadredemption2",
            "Elden Ring": "eldenring"
        }
        
        game_id = game_mapping.get(game_name, game_name.lower().replace(" ", ""))
        return f"{self.nexus_base_url}/{game_id}"
        
    def download_mod(self, mod_url, game_path):
        """Download a mod from Nexus Mods"""
        print(f"Downloading mod from: {mod_url}")
        print(f"Installing to game path: {game_path}")
        
        # This would integrate with Nexus Mods API or manual download
        # For now, just open the URL in browser
        webbrowser.open(mod_url)
        
        return True


class NexusModsGUI(ctk.CTkToplevel):
    def __init__(self, plugin):
        super().__init__()
        self.geometry("800x600")
        self.title("Nexus Mods Integration")
        self.plugin = plugin
        
        self.setup_gui()
        
    def setup_gui(self):
        # Title
        title_label = ctk.CTkLabel(self, text="Nexus Mods Integration", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Game selection frame
        game_frame = ctk.CTkFrame(self)
        game_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(game_frame, text="Select Game:").pack(side="left", padx=5)
        self.game_var = ctk.StringVar(value="Skyrim")
        game_menu = ctk.CTkOptionMenu(
            game_frame, 
            variable=self.game_var,
            values=["Skyrim", "Fallout 4", "Witcher 3", "Cyberpunk 2077", "Red Dead Redemption 2", "Elden Ring"]
        )
        game_menu.pack(side="left", padx=5)
        
        # Mod URL input frame
        url_frame = ctk.CTkFrame(self)
        url_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(url_frame, text="Nexus Mod URL:").pack(side="left", padx=5)
        self.url_entry = ctk.CTkEntry(url_frame, width=400)
        self.url_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Buttons frame
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(fill="x", padx=10, pady=5)
        
        self.browse_btn = ctk.CTkButton(
            button_frame,
            text="Browse Nexus Mods",
            command=self.browse_nexus_mods
        )
        self.browse_btn.pack(side="left", padx=5)
        
        self.download_btn = ctk.CTkButton(
            button_frame,
            text="Download Mod",
            command=self.download_mod
        )
        self.download_btn.pack(side="left", padx=5)
        
        # Mod list frame
        list_frame = ctk.CTkFrame(self)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        ctk.CTkLabel(list_frame, text="Installed Mods:", font=("Arial", 12, "bold")).pack(pady=5)
        
        self.mod_list = CTkListbox(list_frame)
        self.mod_list.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(self, text="Ready", font=("Arial", 10))
        self.status_label.pack(pady=5)
        
        self.load_mod_list()
        
    def browse_nexus_mods(self):
        """Open Nexus Mods for the selected game"""
        game_name = self.game_var.get()
        nexus_url = self.plugin.get_game_nexus_url(game_name)
        webbrowser.open(nexus_url)
        self.status_label.configure(text=f"Opened Nexus Mods for {game_name}")
        
    def download_mod(self):
        """Download the mod from the URL"""
        mod_url = self.url_entry.get().strip()
        if not mod_url:
            self.status_label.configure(text="Error: Please enter a mod URL")
            return
            
        if "nexusmods.com" not in mod_url:
            self.status_label.configure(text="Error: Please enter a valid Nexus Mods URL")
            return
            
        game_name = self.game_var.get()
        game_path = self.plugin.game_path or "Game path not set"
        
        success = self.plugin.download_mod(mod_url, game_path)
        if success:
            self.status_label.configure(text=f"Downloading mod for {game_name}")
            self.add_mod_to_list(mod_url, game_name)
        else:
            self.status_label.configure(text="Error downloading mod")
            
    def add_mod_to_list(self, mod_url, game_name):
        """Add a mod to the installed mods list"""
        # Extract mod name from URL
        try:
            parsed_url = urlparse(mod_url)
            path_parts = parsed_url.path.split('/')
            mod_name = path_parts[-1] if path_parts[-1] else path_parts[-2]
            mod_name = mod_name.replace('-', ' ').title()
        except:
            mod_name = "Unknown Mod"
            
        self.mod_list.insert("end", f"{mod_name} ({game_name})")
        
    def load_mod_list(self):
        """Load the list of installed mods"""
        # This would load from a saved file
        # For now, just add some example mods
        example_mods = [
            "SkyUI (Skyrim)",
            "Unofficial Skyrim Patch (Skyrim)",
            "F4SE (Fallout 4)",
            "Script Extender (Witcher 3)"
        ]
        
        for mod in example_mods:
            self.mod_list.insert("end", mod)

