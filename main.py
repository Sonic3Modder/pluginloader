import os
import sys
import vdf
import customtkinter as ctk
from CTkListbox import CTkListbox
from plugin_loader import PluginLoader
from game_selector import GameSelector

class ModManagerGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("800x600")
        self.title("UGMM - Universal Gun Mod Manager")
        self.plugin_loader = PluginLoader()
        
        # Initialize game selection
        self.game_path = None
        self.game_id = None
        self.game_name = None
        self.plugins = {}  # Store loaded plugins
        self.setup_gui()
        self.refresh_plugins()

    def setup_gui(self):
        # Game info frame
        self.game_frame = ctk.CTkFrame(self)
        self.game_frame.pack(fill="x", padx=10, pady=5)
        
        self.game_label = ctk.CTkLabel(self.game_frame, text="No game selected")
        self.game_label.pack(side="left", padx=5)
        
        self.select_game_btn = ctk.CTkButton(
            self.game_frame, 
            text="Select Game",
            command=self.select_game
        )
        self.select_game_btn.pack(side="right", padx=5)

        # Plugin list frame
        self.plugin_frame = ctk.CTkFrame(self)
        self.plugin_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Plugin listbox
        self.plugin_list = CTkListbox(self.plugin_frame)
        self.plugin_list.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Plugin info frame
        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(fill="x", padx=10, pady=5)
        
        self.plugin_info = ctk.CTkTextbox(self.info_frame, height=100)
        self.plugin_info.pack(fill="x", padx=5, pady=5)
        
        # Control buttons
        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.pack(fill="x", padx=10, pady=5)
        
        self.refresh_btn = ctk.CTkButton(
            self.button_frame,
            text="Refresh Plugins",
            command=self.refresh_plugins
        )
        self.refresh_btn.pack(side="left", padx=5)
        
        self.run_btn = ctk.CTkButton(
            self.button_frame,
            text="Run Selected",
            command=self.run_selected_plugin
        )
        self.run_btn.pack(side="left", padx=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(self, text="Ready", font=("Arial", 10))
        self.status_label.pack(pady=5)
        
        # Bind selection event
        self.plugin_list.bind("<<ListboxSelect>>", self.on_plugin_select)

    def select_game(self):
        selector = GameSelector(self)
        selector.wait_window()
        if selector.selected_game:
            self.game_id = selector.selected_game
            self.game_path = selector.game_path
            self.game_name = selector.game_name
            self.game_label.configure(text=f"Selected game: {self.game_name}")
            self.status_label.configure(text=f"Game selected: {self.game_name}")
            self.refresh_plugins()

    def refresh_plugins(self):
        self.plugin_list.delete("all")
        self.plugins = self.plugin_loader.discover_plugins()
        
        if not self.plugins:
            self.plugin_list.insert("end", "No plugins found")
            self.status_label.configure(text="No plugins found")
            return
            
        for name, plugin in self.plugins.items():
            plugin.game_path = self.game_path
            self.plugin_list.insert("end", f"{plugin.name} (v{plugin.version})")
        
        self.status_label.configure(text=f"Found {len(self.plugins)} plugins")

    def on_plugin_select(self, event):
        """Handle plugin selection"""
        selection = self.plugin_list.curselection()
        if selection:
            index = selection[0]
            plugin_name = list(self.plugins.keys())[index]
            plugin = self.plugins[plugin_name]
            
            # Display plugin info
            self.plugin_info.delete("1.0", "end")
            self.plugin_info.insert("end", f"Name: {plugin.name}\n")
            self.plugin_info.insert("end", f"Version: {plugin.version}\n")
            self.plugin_info.insert("end", f"Description: {plugin.description}\n")
            if hasattr(plugin, 'game_type') and plugin.game_type:
                self.plugin_info.insert("end", f"Game Type: {plugin.game_type}\n")
            if hasattr(plugin, 'download_link') and plugin.download_link:
                self.plugin_info.insert("end", f"Download Link: {plugin.download_link}\n")
            if hasattr(plugin, 'target_game') and plugin.target_game:
                self.plugin_info.insert("end", f"Target Game: {plugin.target_game}\n")
            if plugin.required_game_id:
                self.plugin_info.insert("end", f"Required Game ID: {plugin.required_game_id}\n")
            self.plugin_info.insert("end", f"Game Path: {self.game_path or 'Not set'}\n")

    def run_selected_plugin(self):
        if not self.game_path:
            self.status_label.configure(text="Error: No game selected")
            return
            
        selection = self.plugin_list.curselection()
        if not selection:
            self.status_label.configure(text="Error: No plugin selected")
            return
            
        index = selection[0]
        plugin_name = list(self.plugins.keys())[index]
        
        try:
            result = self.plugin_loader.execute_plugin(plugin_name)
            if result:
                self.status_label.configure(text=f"Successfully executed {plugin_name}")
            else:
                self.status_label.configure(text=f"Plugin {plugin_name} execution failed")
        except Exception as e:
            self.status_label.configure(text=f"Error running plugin: {str(e)}")
            print(f"Error running plugin {plugin_name}: {e}")

if __name__ == "__main__":
    app = ModManagerGUI()
    app.mainloop()
