# orchestrator.py
import time
import logging
from pathlib import Path
from datetime import datetime
from config.settings import settings
from config.gemini_client import gemini_client

logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Orchestrator:
    def __init__(self):
        self.vault_path = settings.VAULT_PATH
        self.needs_action = settings.NEEDS_ACTION
        self.plans = settings.PLANS
        self.done = settings.DONE
        self.pending_approval = settings.PENDING_APPROVAL
        
        settings.ensure_directories()
    
    def process_needs_action(self):
        """Check Needs_Action folder and process items"""
        action_files = list(self.needs_action.glob('*.md'))
        
        if not action_files:
            logger.info('No action items found')
            return
        
        logger.info(f'Found {len(action_files)} items to process')
        
        for action_file in action_files:
            try:
                self.process_single_item(action_file)
            except Exception as e:
                logger.error(f'Error processing {action_file.name}: {e}')
    
    def process_single_item(self, action_file: Path):
        """Process a single action item"""
        logger.info(f'Processing: {action_file.name}')
        
        # Read the action file
        content = action_file.read_text()
        
        # Use Gemini to analyze and create plan
        prompt = f"""Analyze this task and create an action plan.

Task file: {action_file.name}
Content:
{content}

Create a plan with:
1. Summary of what needs to be done
2. Step-by-step checklist
3. Whether human approval is needed

Format your response as a markdown plan."""

        plan = gemini_client.generate_response(prompt)
        
        # Create plan file
        plan_file = self.plans / f'PLAN_{action_file.stem}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.md'
        plan_file.write_text(f"""---
created: {datetime.now().isoformat()}
source: {action_file.name}
status: active
---

{plan}
""")
        
        logger.info(f'Created plan: {plan_file.name}')
        
        # Move original to done (in dry run mode)
        if settings.DRY_RUN:
            logger.info(f'[DRY RUN] Would move {action_file.name} to Done/')
        else:
            done_file = self.done / action_file.name
            action_file.rename(done_file)
            logger.info(f'Moved to Done: {action_file.name}')
    
    def update_dashboard(self):
        """Update the main dashboard"""
        dashboard_path = self.vault_path / 'Dashboard.md'
        
        pending_count = len(list(self.needs_action.glob('*.md')))
        plans_count = len(list(self.plans.glob('*.md')))
        done_count = len(list(self.done.glob('*.md')))
        approval_count = len(list(self.pending_approval.glob('*.md')))
        
        dashboard_content = f"""# AI Employee Dashboard

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Quick Stats
- **Tasks Pending:** {pending_count}
- **Active Plans:** {plans_count}
- **Tasks Completed:** {done_count}
- **Approvals Needed:** {approval_count}

## Recent Activity
"""
        
        # Add recent done items
        done_files = sorted(self.done.glob('*.md'), key=lambda x: x.stat().st_mtime, reverse=True)[:5]
        if done_files:
            for done_file in done_files:
                mod_time = datetime.fromtimestamp(done_file.stat().st_mtime)
                dashboard_content += f"- [{mod_time.strftime('%Y-%m-%d %H:%M')}] {done_file.stem}\n"
        else:
            dashboard_content += "*No activity yet*\n"
        
        dashboard_content += "\n---\n*Dashboard auto-updated by AI Employee*\n"
        
        dashboard_path.write_text(dashboard_content)
        logger.info('Dashboard updated')
    
    def run_once(self):
        """Run one cycle of processing"""
        logger.info('=== Starting Orchestrator Cycle ===')
        self.process_needs_action()
        self.update_dashboard()
        logger.info('=== Cycle Complete ===\n')
    
    def run_continuous(self, interval: int = 60):
        """Run continuously with specified interval"""
        logger.info(f'Starting continuous mode (check every {interval}s)')
        while True:
            try:
                self.run_once()
                time.sleep(interval)
            except KeyboardInterrupt:
                logger.info('Shutting down...')
                break
            except Exception as e:
                logger.error(f'Orchestrator error: {e}', exc_info=True)
                time.sleep(interval)

if __name__ == "__main__":
    import sys
    
    orchestrator = Orchestrator()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--continuous':
        orchestrator.run_continuous()
    else:
        orchestrator.run_once()