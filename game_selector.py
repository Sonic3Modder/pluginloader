import os
import sys
import json
import vdf
import customtkinter as ctk
from typing import Dict, List
from game_manager import GameManager

class GameSelector(ctk.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("600x500")
        self.title("UGMM - Select Game")
        
        self.selected_game = None
        self.game_path = None
        self.game_name = None
        
        # Initialize game manager
        self.game_manager = GameManager()
        
        self.setup_gui()
        self.load_supported_games()

    def setup_gui(self):
        # Title
        title_label = ctk.CTkLabel(self, text="Select a Game", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Scrollable frame for game buttons
        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=550, height=400)
        self.scrollable_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(self, text="", font=("Arial", 10))
        self.status_label.pack(pady=5)

    def load_supported_games(self):
        """Load games from GameManager and create buttons"""
        try:
            installed_games = self.get_installed_steam_games()
            supported_games = self.game_manager.get_games()
            
            if not supported_games:
                self.status_label.configure(text="No supported games found in JSON file")
                return
            
            # Filter to only show installed supported games
            installed_supported = self.game_manager.get_installed_games(installed_games)
            
            if not installed_supported:
                self.status_label.configure(text="No supported games are currently installed")
                return
            
            for game in installed_supported:
                appid = game["appid"]
                name = game["name"]
                description = game["description"]
                launcher = game["launcher"]
                vdf_number = game["vdf_number"]
                game_path = game["installed_path"]
                
                # Create button frame
                button_frame = ctk.CTkFrame(self.scrollable_frame)
                button_frame.pack(fill="x", padx=5, pady=2)
                
                # Game info
                info_frame = ctk.CTkFrame(button_frame)
                info_frame.pack(fill="x", padx=5, pady=5)
                
                name_label = ctk.CTkLabel(
                    info_frame, 
                    text=name, 
                    font=("Arial", 12, "bold")
                )
                name_label.pack(anchor="w", padx=5)
                
                desc_label = ctk.CTkLabel(
                    info_frame, 
                    text=description,
                    font=("Arial", 10)
                )
                desc_label.pack(anchor="w", padx=5)
                
                # Game details
                details_text = f"AppID: {appid} | Launcher: {launcher} | VDF: {vdf_number} | Status: Installed"
                
                details_label = ctk.CTkLabel(
                    info_frame, 
                    text=details_text,
                    font=("Arial", 9)
                )
                details_label.pack(anchor="w", padx=5)
                
                # Select button
                select_btn = ctk.CTkButton(
                    button_frame,
                    text="Select Game",
                    command=lambda aid=appid, n=name, p=game_path: self.select_game(aid, n, p)
                )
                select_btn.pack(pady=5)
                
            self.status_label.configure(text=f"Found {len(installed_supported)} installed supported games")
                
        except Exception as e:
            self.status_label.configure(text=f"Error loading games: {str(e)}")

    def get_installed_steam_games(self) -> Dict[int, str]:
        """Get list of installed Steam games"""
        games = {}
        steam_path = self.get_steam_path()
        library_file = os.path.join(steam_path, "steamapps", "libraryfolders.vdf")
        
        if os.path.exists(library_file):
            try:
                with open(library_file, encoding="utf-8") as f:
                    libraries = vdf.load(f)
                    
                for _, folder in libraries["libraryfolders"].items():
                    if isinstance(folder, dict) and "apps" in folder:
                        for appid in folder["apps"]:
                            manifest = os.path.join(folder["path"], "steamapps", f"appmanifest_{appid}.acf")
                            if os.path.exists(manifest):
                                try:
                                    with open(manifest, encoding="utf-8") as f:
                                        data = vdf.load(f)
                                        install_dir = os.path.join(folder["path"], "steamapps", "common", data["AppState"]["installdir"])
                                        games[int(appid)] = install_dir
                                except Exception as e:
                                    print(f"Error reading manifest for appid {appid}: {e}")
            except Exception as e:
                print(f"Error reading Steam library: {e}")
        
        return games

    def get_steam_path(self):
        if sys.platform.startswith("win"):
            return os.path.expandvars(r"%ProgramFiles(x86)%\Steam")
        elif sys.platform.startswith("linux"):
            return os.path.expanduser("~/.steam/steam")
        elif sys.platform == "darwin":
            return os.path.expanduser("~/Library/Application Support/Steam")
        else:
            raise RuntimeError("Unsupported OS")

    def select_game(self, appid: int, name: str, path: str):
        """Select a game and close the window"""
        self.selected_game = appid
        self.game_name = name
        self.game_path = path
        self.destroy()