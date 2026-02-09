# main.py
import sys
import logging
from pathlib import Path
from config.settings import settings
from orchestrator import Orchestrator
from watchers.filesystem_watcher import start_filesystem_watcher
import threading

logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def print_banner():
    banner = """
╔═══════════════════════════════════════════╗
║   Personal AI Employee - Bronze Tier      ║
║   Powered by Gemini API                   ║
╚═══════════════════════════════════════════╝
"""
    print(banner)
    print(f"Vault Path: {settings.VAULT_PATH}")
    print(f"Dry Run Mode: {settings.DRY_RUN}")
    print(f"\nDirectories created:")
    print(f"  - {settings.NEEDS_ACTION}")
    print(f"  - {settings.PLANS}")
    print(f"  - {settings.DONE}")
    print(f"  - {settings.PENDING_APPROVAL}")
    print()

def run_bronze_tier():
    """Run Bronze Tier: Orchestrator + File Watcher"""
    print_banner()
    
    # Ensure all directories exist
    settings.ensure_directories()
    
    # Create drop folder
    drop_folder = Path("./drop_folder")
    drop_folder.mkdir(exist_ok=True)
    
    print("Starting services...")
    print("1. File System Watcher (watching ./drop_folder)")
    print("2. Orchestrator (processing every 60s)")
    print("\nPress Ctrl+C to stop\n")
    
    # Start file watcher in separate thread
    watcher_thread = threading.Thread(
        target=start_filesystem_watcher,
        args=("./drop_folder",),
        daemon=True
    )
    watcher_thread.start()
    
    # Start orchestrator in main thread
    orchestrator = Orchestrator()
    orchestrator.run_continuous(interval=60)

def run_manual_test():
    """Run a single test cycle"""
    print_banner()
    print("Running manual test cycle...\n")
    
    orchestrator = Orchestrator()
    orchestrator.run_once()
    
    print("\nTest complete! Check AI_Employee_Vault/ for results")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            run_manual_test()
        elif sys.argv[1] == "--continuous":
            run_bronze_tier()
        else:
            print("Usage:")
            print("  python main.py --test         # Run single test")
            print("  python main.py --continuous   # Run continuously")
    else:
        print("Usage:")
        print("  python main.py --test         # Run single test")
        print("  python main.py --continuous   # Run continuously")