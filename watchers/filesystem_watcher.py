# watchers/filesystem_watcher.py
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import shutil
from datetime import datetime
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, watch_path: str):
        self.watch_path = Path(watch_path)
        self.needs_action = settings.NEEDS_ACTION
        
    def on_created(self, event):
        if event.is_directory:
            return
            
        source = Path(event.src_path)
        
        # Ignore hidden files and temp files
        if source.name.startswith('.') or source.name.startswith('~'):
            return
        
        # Copy file to needs action
        dest = self.needs_action / f'FILE_{source.name}'
        try:
            shutil.copy2(source, dest)
            self.create_metadata(source, dest)
            logger.info(f'Processed file drop: {source.name}')
        except Exception as e:
            logger.error(f'Error processing {source}: {e}')
    
    def create_metadata(self, source: Path, dest: Path):
        """Create metadata file for the dropped file"""
        meta_path = dest.with_suffix('.md')
        content = f'''---
type: file_drop
original_name: {source.name}
size: {source.stat().st_size} bytes
created: {datetime.now().isoformat()}
status: pending
---

# New File Dropped

**File:** {source.name}  
**Size:** {source.stat().st_size:,} bytes  
**Location:** {dest}

## Suggested Actions
- [ ] Review file contents
- [ ] Categorize and move to appropriate folder
- [ ] Process if action required

'''
        meta_path.write_text(content)

def start_filesystem_watcher(watch_path: str = "./drop_folder"):
    """Start watching a folder for new files"""
    watch_folder = Path(watch_path)
    watch_folder.mkdir(exist_ok=True)
    
    event_handler = DropFolderHandler(watch_path)
    observer = Observer()
    observer.schedule(event_handler, str(watch_folder), recursive=False)
    observer.start()
    
    logger.info(f'Watching folder: {watch_folder.absolute()}')
    
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_filesystem_watcher()