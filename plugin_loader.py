import os
import importlib.util
import logging
from typing import Dict
from plugin_base import PluginBase

class PluginLoader:
    def __init__(self, plugin_directory="plugins"):
        self.plugin_directory = plugin_directory
        self.plugins: Dict[str, PluginBase] = {}
        self.logger = self._setup_logger()

    def _setup_logger(self):
        logger = logging.getLogger("PluginLoader")
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger

    def discover_plugins(self) -> Dict[str, PluginBase]:
        """Scan plugins directory and load all valid plugins"""
        if not os.path.exists(self.plugin_directory):
            os.makedirs(self.plugin_directory)
            self.logger.info(f"Created plugin directory: {self.plugin_directory}")
            return {}

        for filename in os.listdir(self.plugin_directory):
            if filename.endswith('.py') and not filename.startswith('__'):
                plugin_path = os.path.join(self.plugin_directory, filename)
                try:
                    plugin_name = os.path.splitext(filename)[0]
                    spec = importlib.util.spec_from_file_location(plugin_name, plugin_path)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)

                    if hasattr(module, 'Plugin') and issubclass(module.Plugin, PluginBase):
                        plugin = module.Plugin()
                        self.plugins[plugin_name] = plugin
                        self.logger.info(f"Loaded plugin: {plugin.name} v{plugin.version}")
                except Exception as e:
                    self.logger.error(f"Failed to load plugin {filename}: {str(e)}")

        return self.plugins

    def execute_plugin(self, plugin_name: str, *args, **kwargs):
        """Execute a specific plugin"""
        if plugin_name in self.plugins:
            plugin = self.plugins[plugin_name]
            if plugin.validate():
                try:
                    return plugin.execute(*args, **kwargs)
                except Exception as e:
                    self.logger.error(f"Error executing plugin {plugin_name}: {str(e)}")
                    raise
            else:
                self.logger.error(f"Plugin {plugin_name} validation failed")
                raise ValueError(f"Plugin {plugin_name} validation failed")
        else:
            raise KeyError(f"Plugin {plugin_name} not found")