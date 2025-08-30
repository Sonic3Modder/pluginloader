# UGMM - Universal Gun Mod Manager - Plugin Development Guide

## Overview

UGMM (Universal Gun Mod Manager) is a Python library that provides a flexible plugin system for managing game mods and configurations. This guide will help you create plugins that can add games to the supported games list, manage mod files, and extend the functionality of the UGMM system.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Plugin Structure](#plugin-structure)
3. [PluginBase Class](#pluginbase-class)
4. [GameManager API](#gamemanager-api)
5. [Creating Your First Plugin](#creating-your-first-plugin)
6. [Advanced Plugin Examples](#advanced-plugin-examples)
7. [Best Practices](#best-practices)
8. [Publishing to PyPI](#publishing-to-pypi)

## Getting Started

### Installation

```bash
pip install ugmm
```

### Basic Plugin Template

```python
from plugin_base import PluginBase

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Your Plugin Name"
        self.description = "Description of what your plugin does"
        self.version = "1.0.0"
        self.required_game_id = None  # Steam AppID or None for universal
        
    def execute(self, *args, **kwargs):
        """Main plugin functionality goes here"""
        pass
        
    def validate(self) -> bool:
        """Validate if the plugin can run"""
        return True
```

## Plugin Structure

### Required Components

Every plugin must have:

1. **Plugin Class**: Inherits from `PluginBase`
2. **`__init__` method**: Sets up plugin metadata
3. **`execute` method**: Contains the main plugin logic
4. **`validate` method**: Validates plugin can run

### Optional Components

- **Enhanced metadata**: `game_type`, `download_link`, `target_game`
- **Game-specific logic**: Use `required_game_id` for game-specific plugins
- **File handling**: Work with mod files and game directories

## PluginBase Class

### Properties

| Property | Type | Description |
|----------|------|-------------|
| `name` | str | Plugin display name |
| `description` | str | Plugin description |
| `version` | str | Plugin version (semantic versioning) |
| `required_game_id` | int/None | Steam AppID for game-specific plugins |
| `game_path` | str | Path to the current game installation |
| `game_manager` | GameManager | Access to game management functions |
| `game_type` | str | Type of game (e.g., "FPS", "RPG", "Strategy") |
| `download_link` | str | URL where plugin can be downloaded |
| `target_game` | str | Specific game name this plugin targets |

### Methods

#### `execute(*args, **kwargs)`
**Abstract method** - Must be implemented by all plugins.

```python
def execute(self, *args, **kwargs):
    """
    Main plugin functionality.
    
    Args:
        *args: Variable arguments passed to the plugin
        **kwargs: Keyword arguments passed to the plugin
        
    Returns:
        bool: True if successful, False otherwise
    """
    pass
```

#### `validate() -> bool`
Validates if the plugin can run with the current game.

```python
def validate(self) -> bool:
    """
    Validate if the plugin can run.
    
    Returns:
        bool: True if validation passes, False otherwise
    """
    return True
```

## GameManager API

The `GameManager` class provides methods to interact with the supported games list.

### Core Methods

#### `add_game(name, appid, launcher="steam", vdf_number=None, description="", nexus_mod_loader_link="", file_extensions=None) -> bool`

Adds a new game to the supported games list.

```python
success = self.game_manager.add_game(
    name="Pizza Tower",
    appid=2231450,
    launcher="steam",
    description="A fast-paced 2D platformer",
    nexus_mod_loader_link="https://www.nexusmods.com/pizzatower/mods/",
    file_extensions=["xdelta", "zip", "rar"]
)
```

**Parameters:**
- `name` (str): Game name
- `appid` (int): Steam AppID
- `launcher` (str): Game launcher (default: "steam")
- `vdf_number` (int): VDF number (defaults to appid)
- `description` (str): Game description
- `nexus_mod_loader_link` (str): Link to Nexus mods page
- `file_extensions` (List[str]): Supported file extensions

#### `get_games() -> List[Dict]`

Returns all supported games.

```python
games = self.game_manager.get_games()
for game in games:
    print(f"{game['name']}: {game['appid']}")
```

#### `get_game_by_appid(appid: int) -> Optional[Dict]`

Gets a specific game by its AppID.

```python
game = self.game_manager.get_game_by_appid(2231450)
if game:
    print(f"Found game: {game['name']}")
```

#### `remove_game(appid: int) -> bool`

Removes a game from the supported list.

```python
success = self.game_manager.remove_game(2231450)
```

#### `update_game(appid: int, **kwargs) -> bool`

Updates an existing game's properties.

```python
success = self.game_manager.update_game(
    2231450, 
    description="Updated description",
    file_extensions=["xdelta", "zip", "rar", "7z"]
)
```

## Creating Your First Plugin

### Example 1: Simple Game Addition Plugin

```python
from plugin_base import PluginBase

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Pizza Tower Plugin"
        self.description = "Adds Pizza Tower with xdelta file support"
        self.version = "1.0.0"
        self.required_game_id = None
        
        # Enhanced metadata
        self.game_type = "Platformer"
        self.download_link = "https://github.com/your-repo/pizza-tower-plugin"
        self.target_game = "Pizza Tower"
        
    def execute(self, *args, **kwargs):
        """Add Pizza Tower to supported games"""
        print(f"Running {self.name} v{self.version}")
        
        success = self.game_manager.add_game(
            name="Pizza Tower",
            appid=2231450,
            launcher="steam",
            description="A fast-paced 2D platformer with unique mechanics",
            nexus_mod_loader_link="https://www.nexusmods.com/pizzatower/mods/",
            file_extensions=["xdelta", "zip", "rar"]
        )
        
        if success:
            print("Successfully added Pizza Tower to supported games")
            return True
        else:
            print("Failed to add Pizza Tower (might already exist)")
            return False
        
    def validate(self) -> bool:
        return True
```

### Example 2: Game-Specific Plugin

```python
from plugin_base import PluginBase

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Control Mod Manager"
        self.description = "Manages Control mods and configurations"
        self.version = "1.0.0"
        self.required_game_id = 870780  # Control's AppID
        
        self.game_type = "Action-Adventure"
        self.target_game = "Control"
        
    def execute(self, *args, **kwargs):
        """Manage Control mods"""
        if not self.validate():
            return False
            
        print(f"Managing mods for {self.target_game}")
        print(f"Game path: {self.game_path}")
        
        # Your mod management logic here
        return True
        
    def validate(self) -> bool:
        """Check if Control is installed"""
        if self.game_path is None:
            print("Error: Control not found or not installed")
            return False
        return True
```

## Advanced Plugin Examples

### Example 3: Multi-Game Plugin

```python
from plugin_base import PluginBase

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Bethesda Games Plugin"
        self.description = "Adds multiple Bethesda games with mod support"
        self.version = "1.0.0"
        self.required_game_id = None
        
        self.game_type = "RPG"
        self.target_game = "Multiple Bethesda Games"
        
    def execute(self, *args, **kwargs):
        """Add multiple Bethesda games"""
        print(f"Running {self.name} v{self.version}")
        
        bethesda_games = [
            {
                "name": "Skyrim Special Edition",
                "appid": 489830,
                "description": "The Elder Scrolls V: Skyrim Special Edition",
                "nexus_link": "https://www.nexusmods.com/skyrimspecialedition/mods/",
                "extensions": ["esp", "esm", "bsa", "zip", "rar", "7z"]
            },
            {
                "name": "Fallout 4",
                "appid": 377160,
                "description": "Fallout 4",
                "nexus_link": "https://www.nexusmods.com/fallout4/mods/",
                "extensions": ["esp", "esm", "ba2", "zip", "rar", "7z"]
            }
        ]
        
        success_count = 0
        for game in bethesda_games:
            success = self.game_manager.add_game(
                name=game["name"],
                appid=game["appid"],
                launcher="steam",
                description=game["description"],
                nexus_mod_loader_link=game["nexus_link"],
                file_extensions=game["extensions"]
            )
            
            if success:
                print(f"Added {game['name']}")
                success_count += 1
            else:
                print(f"Failed to add {game['name']}")
        
        print(f"Successfully added {success_count} games")
        return success_count > 0
        
    def validate(self) -> bool:
        return True
```

### Example 4: Mod File Handler Plugin

```python
import os
import shutil
from plugin_base import PluginBase

class Plugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "Mod File Handler"
        self.description = "Handles mod file operations for supported games"
        self.version = "1.0.0"
        self.required_game_id = None
        
    def execute(self, mod_file_path=None, *args, **kwargs):
        """Handle mod file operations"""
        if not mod_file_path:
            print("No mod file specified")
            return False
            
        if not os.path.exists(mod_file_path):
            print(f"Mod file not found: {mod_file_path}")
            return False
            
        # Get file extension
        file_ext = os.path.splitext(mod_file_path)[1].lower().lstrip('.')
        
        # Find games that support this file extension
        supported_games = []
        for game in self.game_manager.get_games():
            if file_ext in game.get('file_extensions', []):
                supported_games.append(game)
        
        if not supported_games:
            print(f"No games found that support .{file_ext} files")
            return False
            
        print(f"Found {len(supported_games)} games supporting .{file_ext} files:")
        for game in supported_games:
            print(f"  - {game['name']}")
            
        return True
        
    def validate(self) -> bool:
        return True
```

## Best Practices

### 1. Plugin Naming and Structure

- Use descriptive plugin names
- Follow semantic versioning (e.g., "1.0.0", "1.1.0", "2.0.0")
- Provide clear descriptions
- Use consistent file naming: `your_plugin_name_plugin.py`

### 2. Error Handling

```python
def execute(self, *args, **kwargs):
    try:
        # Your plugin logic here
        return True
    except Exception as e:
        print(f"Plugin error: {e}")
        return False
```

### 3. Validation

Always implement proper validation:

```python
def validate(self) -> bool:
    if self.required_game_id and not self.game_path:
        print(f"Required game {self.required_game_id} not found")
        return False
    return True
```

### 4. File Extensions

When adding games, include relevant file extensions:

- **Bethesda Games**: `["esp", "esm", "bsa", "ba2", "zip", "rar", "7z"]`
- **Unity Games**: `["dll", "zip", "rar", "7z"]`
- **Custom Formats**: `["xdelta", "tmod", "pak"]`

### 5. Nexus Mod Links

Always provide accurate Nexus mod links:

```python
nexus_mod_loader_link="https://www.nexusmods.com/gamename/mods/"
```

## Publishing to PyPI

### 1. Project Structure

```
your-plugin/
├── setup.py
├── README.md
├── LICENSE
├── your_plugin/
│   ├── __init__.py
│   └── plugin.py
└── examples/
    └── example_usage.py
```

### 2. setup.py Example

```python
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="your-plugin-name",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A plugin for UGMM",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/your-plugin",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "ugmm>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.8",
        ],
    },
)
```

### 3. Publishing Steps

```bash
# Install build tools
pip install build twine

# Build the package
python -m build

# Upload to PyPI
twine upload dist/*
```

### 4. Plugin Installation

Users can install your plugin with:

```bash
pip install your-plugin-name
```

And use it in their UGMM setup.

## Support and Contributing

For questions, issues, or contributions:

1. Check the [UGMM documentation](https://github.com/your-repo/ugmm)
2. Open an issue on GitHub
3. Submit a pull request with your improvements

## License

This documentation is provided under the same license as the UGMM project. Please check the main project repository for the specific license terms.
