# watchers/base_watcher.py
import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime
from config.settings import settings

logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class BaseWatcher(ABC):
    def __init__(self, check_interval: int = 60):
        self.vault_path = settings.VAULT_PATH
        self.needs_action = settings.NEEDS_ACTION
        self.check_interval = check_interval
        self.logger = logging.getLogger(self.__class__.__name__)
        self.processed_ids = set()
        
        # Ensure directories exist
        settings.ensure_directories()
    
    @abstractmethod
    def check_for_updates(self) -> list:
        """Return list of new items to process"""
        pass
    
    @abstractmethod
    def create_action_file(self, item) -> Path:
        """Create .md file in Needs_Action folder"""
        pass
    
    def run(self):
        """Main loop"""
        self.logger.info(f'Starting {self.__class__.__name__}')
        while True:
            try:
                items = self.check_for_updates()
                for item in items:
                    filepath = self.create_action_file(item)
                    self.logger.info(f'Created action file: {filepath}')
            except Exception as e:
                self.logger.error(f'Error: {e}', exc_info=True)
            
            time.sleep(self.check_interval)