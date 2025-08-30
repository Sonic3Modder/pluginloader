from plugin_base import PluginBase
import json
import os
import shutil
import customtkinter as ctk
from CTkListbox import CTkListbox

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Mod Manager"
        self.description = "Plugin for managing mod installations, enabling/disabling mods"
        self.version = "1.0.0"
        self.required_game_id = None  # Works with any game
        
        # Enhanced metadata
        self.game_type = "Mod Management"
        self.download_link = "https://github.com/your-repo/mod-manager-plugin"
        self.target_game = "All Games"
        
        # Mod management configuration
        self.mods_file = "installed_mods.json"
        self.mods_data = self.load_mods_data()
        
    def execute(self, *args, **kwargs):
        """Open the mod manager GUI"""
        print(f"Running {self.name} v{self.version}")
        self.open_mod_manager_gui()
        return True
        
    def validate(self) -> bool:
        """Validate if the plugin can run"""
        return True
        
    def load_mods_data(self):
        """Load mods data from JSON file"""
        try:
            if os.path.exists(self.mods_file):
                with open(self.mods_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading mods data: {e}")
        return {"mods": []}
        
    def save_mods_data(self):
        """Save mods data to JSON file"""
        try:
            with open(self.mods_file, 'w') as f:
                json.dump(self.mods_data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving mods data: {e}")
            return False
        
    def add_mod(self, mod_name, mod_path, game_name, enabled=True):
        """Add a new mod to the list"""
        mod_data = {
            "name": mod_name,
            "path": mod_path,
            "game": game_name,
            "enabled": enabled,
            "installed_date": "2025-08-29"
        }
        
        self.mods_data["mods"].append(mod_data)
        return self.save_mods_data()
        
    def toggle_mod(self, mod_name):
        """Toggle mod enabled/disabled status"""
        for mod in self.mods_data["mods"]:
            if mod["name"] == mod_name:
                mod["enabled"] = not mod["enabled"]
                return self.save_mods_data()
        return False
        
    def remove_mod(self, mod_name):
        """Remove a mod from the list"""
        self.mods_data["mods"] = [mod for mod in self.mods_data["mods"] if mod["name"] != mod_name]
        return self.save_mods_data()
        
    def open_mod_manager_gui(self):
        """Open the mod manager GUI"""
        self.gui = ModManagerGUI(self)
        self.gui.mainloop()


class ModManagerGUI(ctk.CTkToplevel):
    def __init__(self, plugin):
        super().__init__()
        self.geometry("900x700")
        self.title("Mod Manager")
        self.plugin = plugin
        
        self.setup_gui()
        self.refresh_mods()
        
    def setup_gui(self):
        # Title
        title_label = ctk.CTkLabel(self, text="Mod Manager", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Main content frame
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Left panel - Mod list
        left_frame = ctk.CTkFrame(main_frame)
        left_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        ctk.CTkLabel(left_frame, text="Installed Mods:", font=("Arial", 12, "bold")).pack(pady=5)
        
        self.mod_list = CTkListbox(left_frame)
        self.mod_list.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Right panel - Mod details and controls
        right_frame = ctk.CTkFrame(main_frame)
        right_frame.pack(side="right", fill="y", padx=5, pady=5)
        
        # Mod details
        details_frame = ctk.CTkFrame(right_frame)
        details_frame.pack(fill="x", padx=5, pady=5)
        
        ctk.CTkLabel(details_frame, text="Mod Details:", font=("Arial", 12, "bold")).pack(pady=5)
        
        self.mod_info = ctk.CTkTextbox(details_frame, height=150)
        self.mod_info.pack(fill="x", padx=5, pady=5)
        
        # Control buttons
        button_frame = ctk.CTkFrame(right_frame)
        button_frame.pack(fill="x", padx=5, pady=5)
        
        self.enable_btn = ctk.CTkButton(
            button_frame,
            text="Enable/Disable",
            command=self.toggle_mod
        )
        self.enable_btn.pack(fill="x", padx=5, pady=2)
        
        self.remove_btn = ctk.CTkButton(
            button_frame,
            text="Remove Mod",
            command=self.remove_mod
        )
        self.remove_btn.pack(fill="x", padx=5, pady=2)
        
        # Add mod frame
        add_frame = ctk.CTkFrame(right_frame)
        add_frame.pack(fill="x", padx=5, pady=5)
        
        ctk.CTkLabel(add_frame, text="Add New Mod:", font=("Arial", 12, "bold")).pack(pady=5)
        
        # Mod name input
        name_frame = ctk.CTkFrame(add_frame)
        name_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(name_frame, text="Name:").pack(side="left", padx=5)
        self.name_entry = ctk.CTkEntry(name_frame)
        self.name_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Mod path input
        path_frame = ctk.CTkFrame(add_frame)
        path_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(path_frame, text="Path:").pack(side="left", padx=5)
        self.path_entry = ctk.CTkEntry(path_frame)
        self.path_entry.pack(side="left", fill="x", expand=True, padx=5)
        
        # Game selection
        game_frame = ctk.CTkFrame(add_frame)
        game_frame.pack(fill="x", padx=5, pady=2)
        ctk.CTkLabel(game_frame, text="Game:").pack(side="left", padx=5)
        self.game_var = ctk.StringVar(value="Skyrim")
        game_menu = ctk.CTkOptionMenu(
            game_frame,
            variable=self.game_var,
            values=["Skyrim", "Fallout 4", "Witcher 3", "Cyberpunk 2077", "Red Dead Redemption 2", "Elden Ring"]
        )
        game_menu.pack(side="left", padx=5)
        
        # Add button
        self.add_btn = ctk.CTkButton(
            add_frame,
            text="Add Mod",
            command=self.add_mod
        )
        self.add_btn.pack(fill="x", padx=5, pady=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(self, text="Ready", font=("Arial", 10))
        self.status_label.pack(pady=5)
        
        # Bind selection event
        self.mod_list.bind("<<ListboxSelect>>", self.on_mod_select)
        
    def refresh_mods(self):
        """Refresh the mods list"""
        self.mod_list.delete("all")
        
        for mod in self.plugin.mods_data["mods"]:
            status = "✓" if mod["enabled"] else "✗"
            display_text = f"{status} {mod['name']} ({mod['game']})"
            self.mod_list.insert("end", display_text)
            
        self.status_label.configure(text=f"Loaded {len(self.plugin.mods_data['mods'])} mods")
        
    def on_mod_select(self, event):
        """Handle mod selection"""
        selection = self.mod_list.curselection()
        if selection:
            index = selection[0]
            mod = self.plugin.mods_data["mods"][index]
            
            # Display mod info
            self.mod_info.delete("1.0", "end")
            self.mod_info.insert("end", f"Name: {mod['name']}\n")
            self.mod_info.insert("end", f"Game: {mod['game']}\n")
            self.mod_info.insert("end", f"Path: {mod['path']}\n")
            self.mod_info.insert("end", f"Status: {'Enabled' if mod['enabled'] else 'Disabled'}\n")
            self.mod_info.insert("end", f"Installed: {mod['installed_date']}\n")
            
    def toggle_mod(self):
        """Toggle selected mod"""
        selection = self.mod_list.curselection()
        if not selection:
            self.status_label.configure(text="Error: No mod selected")
            return
            
        index = selection[0]
        mod = self.plugin.mods_data["mods"][index]
        
        success = self.plugin.toggle_mod(mod["name"])
        if success:
            self.status_label.configure(text=f"Toggled {mod['name']}")
            self.refresh_mods()
        else:
            self.status_label.configure(text="Error toggling mod")
            
    def remove_mod(self):
        """Remove selected mod"""
        selection = self.mod_list.curselection()
        if not selection:
            self.status_label.configure(text="Error: No mod selected")
            return
            
        index = selection[0]
        mod = self.plugin.mods_data["mods"][index]
        
        success = self.plugin.remove_mod(mod["name"])
        if success:
            self.status_label.configure(text=f"Removed {mod['name']}")
            self.refresh_mods()
        else:
            self.status_label.configure(text="Error removing mod")
            
    def add_mod(self):
        """Add a new mod"""
        name = self.name_entry.get().strip()
        path = self.path_entry.get().strip()
        game = self.game_var.get()
        
        if not name or not path:
            self.status_label.configure(text="Error: Name and path are required")
            return
            
        success = self.plugin.add_mod(name, path, game)
        if success:
            self.status_label.configure(text=f"Added {name}")
            self.name_entry.delete(0, "end")
            self.path_entry.delete(0, "end")
            self.refresh_mods()
        else:
            self.status_label.configure(text="Error adding mod")
