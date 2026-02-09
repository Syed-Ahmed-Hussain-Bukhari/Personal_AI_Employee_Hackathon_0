# create_test_data.py
from pathlib import Path
from datetime import datetime
from config.settings import settings

def create_test_task():
    """Create a sample task for testing"""
    settings.ensure_directories()
    
    test_file = settings.NEEDS_ACTION / f'TEST_task_{datetime.now().strftime("%Y%m%d_%H%M%S")}.md'
    
    content = """---
type: test_task
priority: medium
created: {created}
---

# Test Task: Review Project Proposal

A client has sent a project proposal that needs review.

## Details
- Client: Test Client
- Budget: $5,000
- Timeline: 2 weeks
- Deliverables: Website redesign

## Required Actions
- [ ] Review proposal details
- [ ] Check budget feasibility
- [ ] Prepare response draft
- [ ] Schedule follow-up call

## Notes
This is a test task to verify the AI Employee system is working correctly.
""".format(created=datetime.now().isoformat())
    
    test_file.write_text(content)
    print(f"✓ Created test task: {test_file.name}")
    print(f"  Location: {test_file}")
    
    return test_file

if __name__ == "__main__":
    create_test_task()