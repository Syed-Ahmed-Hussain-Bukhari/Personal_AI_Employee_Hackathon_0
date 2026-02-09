# config/settings.py
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # API Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Paths
    VAULT_PATH = Path(os.getenv('VAULT_PATH', './AI_Employee_Vault'))
    NEEDS_ACTION = VAULT_PATH / 'Needs_Action'
    PLANS = VAULT_PATH / 'Plans'
    DONE = VAULT_PATH / 'Done'
    PENDING_APPROVAL = VAULT_PATH / 'Pending_Approval'
    APPROVED = VAULT_PATH / 'Approved'
    LOGS = VAULT_PATH / 'Logs'
    
    # Operation Modes
    DRY_RUN = os.getenv('DRY_RUN', 'true').lower() == 'true'
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def ensure_directories(cls):
        """Create all required directories"""
        for path in [cls.NEEDS_ACTION, cls.PLANS, cls.DONE, 
                     cls.PENDING_APPROVAL, cls.APPROVED, cls.LOGS]:
            path.mkdir(parents=True, exist_ok=True)

settings = Settings()