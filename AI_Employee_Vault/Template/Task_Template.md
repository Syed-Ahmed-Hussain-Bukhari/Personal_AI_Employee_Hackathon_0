cat > AI_Employee_Vault/Templates/Task_Template.md << 'EOF'
---
type: task
priority: medium
category: general
created: {{date}}
status: pending
approval_needed: false
---

# Task Title

## Description

Brief description of what needs to be done.

## Details

- **Who:** 
- **What:** 
- **When:** 
- **Where:** 
- **Why:** 

## Requirements

- [ ] Requirement 1
- [ ] Requirement 2
- [ ] Requirement 3

## Suggested Actions

- [ ] Action step 1
- [ ] Action step 2
- [ ] Action step 3

## Notes

Any additional context or information.

---

**Created:** {{date}}  
**Source:** Manual
EOF
