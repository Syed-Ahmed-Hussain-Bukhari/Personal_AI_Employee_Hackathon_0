# Task Analysis Skill

## Description
Systematic analysis of incoming tasks to determine priority, categorization, required actions, and approval needs.

## When to Use
- New task arrives in Needs_Action folder
- Email requires response
- File dropped for processing
- Project request received
- Any work item needs assessment

## Analysis Framework

### Step 1: Initial Classification

**Determine Task Type:**
- **Communication** - Email, message, call response
- **Project Work** - Development, design, creation
- **Financial** - Payment, invoice, expense review
- **Administrative** - Scheduling, filing, organization
- **Research** - Information gathering, analysis
- **Review** - Content check, approval, feedback
- **Client Service** - Support, inquiry, issue resolution

### Step 2: Priority Assessment

**Priority Levels:**

**HIGH Priority** (Immediate - within 2 hours)
- Client emergencies or issues
- Time-sensitive deadlines (today/tomorrow)
- Revenue-impacting activities
- Legal/compliance matters
- System failures or security issues

**MEDIUM Priority** (Within 24 hours)
- Client inquiries (non-emergency)
- Scheduled deliverables (this week)
- Team requests
- Regular business operations
- Routine communications

**LOW Priority** (Within 3-5 days)
- General organization tasks
- Non-urgent research
- Optional improvements
- Long-term planning
- Low-value administrative work

**Priority Factors:**
1. **Urgency** - How soon is it needed?
2. **Impact** - What's at stake if delayed?
3. **Dependencies** - Who is blocked waiting for this?
4. **Client Status** - New vs. established vs. high-value?
5. **Revenue Potential** - Direct financial impact?

### Step 3: Categorization

**Categories:**

**Email/Communication**
- Requires response
- May need draft approval
- Usually quick turnaround

**Payment/Financial**
- Always requires approval if >$50
- Needs verification
- Tracked in accounting

**Project/Deliverable**
- Has defined scope and timeline
- May be multi-step
- Needs project tracking

**Review/Approval**
- Requires human decision
- Often blocking other work
- Time-sensitive

**Research/Analysis**
- Information gathering
- May take longer
- Outputs inform other decisions

**Administrative**
- Filing, organizing
- Lower priority typically
- Can be batched

### Step 4: Time Estimation

**QUICK** (< 15 minutes)
- Simple email replies
- File organization
- Basic updates
- Status checks

**MEDIUM** (15 minutes - 2 hours)
- Drafting proposals
- Research tasks
- Content review
- Client consultations

**LONG** (2+ hours)
- Project work
- Detailed analysis
- Complex problem-solving
- Multiple deliverables

### Step 5: Approval Analysis

**Requires Approval When:**
- Financial transaction >$50
- New client communication
- Sensitive topics (legal, complaints)
- Policy changes
- External commitments
- Data sharing
- Contract/agreement related
- Brand/reputation impacting

**Auto-Approve When:**
- Routine filing/organization
- Internal updates
- Standard information requests
- Established client communications
- Pre-approved workflows

## Analysis Output Format

```markdown
---
type: [category]
priority: [high/medium/low]
estimated_time: [quick/medium/long]
approval_needed: [yes/no]
category: [specific type]
---

# Task: [Title]

## Analysis Summary
[2-3 sentence overview]

## Priority: [HIGH/MEDIUM/LOW]
**Reasoning:** [Why this priority level]

## Category: [Category Name]

## Time Estimate: [Quick/Medium/Long]
**Estimated Duration:** [X minutes/hours]

## Approval Required: [Yes/No]
**Reasoning:** [Why approval is/isn't needed]

## Suggested Actions
- [ ] [Action 1]
- [ ] [Action 2]
- [ ] [Action 3]

## Next Steps
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Dependencies
- [Any blocking items]
- [Required information]
- [People involved]

## Notes
[Additional context, concerns, or observations]
```

## Analysis Examples

### Example 1: Client Email Inquiry

**Input:**
```
From: new.client@company.com
Subject: Website Redesign Quote Request
Content: Need modern website, mobile responsive, 
budget around $5000, timeline 6 weeks
```

**Analysis:**
```markdown
---
type: email
priority: high
estimated_time: medium
approval_needed: yes
category: client_inquiry
---

# Task: Website Redesign Quote - New Client

## Analysis Summary
New client inquiry for website redesign. High-value 
opportunity ($5K) requiring professional quote response. 
Budget and timeline are reasonable.

## Priority: HIGH
**Reasoning:** New client, revenue opportunity, 
quick response shows professionalism

## Category: Client Inquiry / Sales

## Time Estimate: Medium (30-45 minutes)
**Estimated Duration:** Draft proposal, review rates, 
prepare timeline

## Approval Required: Yes
**Reasoning:** First contact with new client, 
involves pricing and commitments

## Suggested Actions
- [ ] Review client requirements against our capabilities
- [ ] Draft quote using Package A as base ($2,500-5,000 range)
- [ ] Prepare timeline breakdown
- [ ] Create email response with quote
- [ ] Submit for approval

## Next Steps
1. Analyze requirements vs our service packages
2. Draft professional response with quote
3. Include portfolio examples
4. Suggest discovery call
5. Get approval before sending

## Dependencies
- Rates.md for pricing
- Portfolio examples
- Current capacity/timeline

## Notes
Budget matches our Package B. Client mentioned 
mobile-responsive - should emphasize our expertise 
in responsive design.
```

### Example 2: Expense Review

**Input:**
```
Monthly subscription charges detected:
- Adobe Creative Cloud: $54.99
- Notion Team: $15.00 (last login 45 days ago)
- Slack: $8.00
```

**Analysis:**
```markdown
---
type: financial
priority: low
estimated_time: quick
approval_needed: no
category: expense_review
---

# Task: Monthly Subscription Audit

## Analysis Summary
Routine monthly expense review. One subscription 
(Notion) shows low usage and may be candidate for 
cancellation.

## Priority: LOW
**Reasoning:** Not urgent, can be reviewed during 
weekly financial check

## Category: Expense Review

## Time Estimate: Quick (10 minutes)
**Estimated Duration:** Review usage, flag concerns

## Approval Required: No
**Reasoning:** This is just a review/flag activity. 
Actual cancellation would require approval.

## Suggested Actions
- [ ] Check usage logs for Notion
- [ ] Review if Notion has unique features we need
- [ ] Flag for potential cancellation
- [ ] Document findings

## Next Steps
1. Access Notion usage analytics
2. Document last active date
3. Check for duplicate functionality
4. Add to Sunday expense review agenda

## Dependencies
- Access to billing/usage data
- Business Goals for subscription rules

## Notes
Notion shows no activity in 45 days. Could save 
$180/year. Adobe and Slack are actively used daily.
```

### Example 3: Project Task

**Input:**
```
Project: Update authentication system
Requirements: Implement OAuth 2.0, Google login,
migrate existing users
Timeline: 2 weeks
```

**Analysis:**
```markdown
---
type: project
priority: medium
estimated_time: long
approval_needed: yes
category: development
---

# Task: OAuth 2.0 Implementation

## Analysis Summary
Technical project requiring code changes to 
authentication system. Multi-day effort with user 
migration complexity.

## Priority: MEDIUM
**Reasoning:** Important upgrade but not blocking. 
2-week timeline is reasonable, not urgent.

## Category: Development / Project Work

## Time Estimate: Long (12-16 hours)
**Estimated Duration:** Research, implementation, 
testing, migration script

## Approval Required: Yes
**Reasoning:** Significant technical change affecting 
all users, security-critical component

## Suggested Actions
- [ ] Research OAuth 2.0 libraries
- [ ] Design migration strategy
- [ ] Create implementation plan
- [ ] Set up development environment
- [ ] Write migration scripts
- [ ] Test thoroughly

## Next Steps
1. Break down into subtasks
2. Research best libraries for our stack
3. Create detailed technical plan
4. Get plan approved
5. Begin implementation

## Dependencies
- Development environment access
- Current user database schema
- Testing accounts
- Google OAuth credentials

## Notes
Security-critical feature. Must include:
- Comprehensive testing plan
- User migration strategy
- Rollback plan
- Backup existing auth data
```

## Decision Trees

### Priority Decision Tree
```
Is someone blocked? → YES → HIGH
Is it client-facing? → YES → HIGH (if new) / MEDIUM (if established)
Is it time-sensitive (today/tomorrow)? → YES → HIGH
Is it revenue-related? → YES → MEDIUM/HIGH
Is it routine admin? → YES → LOW
Default → MEDIUM
```

### Approval Decision Tree
```
Involves money >$50? → YES → APPROVAL
New client contact? → YES → APPROVAL
Sensitive topic? → YES → APPROVAL
Policy/legal matter? → YES → APPROVAL
External commitment? → YES → APPROVAL
Routine operation? → NO → AUTO-APPROVE
```

### Time Estimation Guide
```
Just reading/filing → QUICK
Single email draft → QUICK
Research + draft → MEDIUM
Multi-step process → MEDIUM
Technical work → LONG
Creative work → LONG
```

## Red Flags (Always Flag These)

🚩 **Legal Keywords:** contract, agreement, terms, lawsuit, violation
🚩 **Financial Issues:** payment failed, overdue, collections, dispute
🚩 **Angry Clients:** complaint, disappointed, frustrated, unacceptable
🚩 **Security:** breach, hack, unauthorized, suspicious
🚩 **Urgent Requests:** ASAP, urgent, emergency, immediately
🚩 **Large Amounts:** >$500, major investment, significant cost

## Best Practices

### ✅ DO:
- Read entire task before analyzing
- Consider context and history
- Check related files/emails
- Note any missing information
- Be conservative with approval needs
- Document reasoning clearly
- Flag anything unusual

### ❌ DON'T:
- Rush the analysis
- Make assumptions without evidence
- Auto-approve sensitive matters
- Ignore red flags
- Forget to check dependencies
- Skip categorization
- Leave vague notes

## Quality Checklist

- [ ] Task type identified correctly
- [ ] Priority level justified with reasoning
- [ ] Time estimate is realistic
- [ ] Approval decision follows rules
- [ ] All suggested actions are specific
- [ ] Next steps are clear and ordered
- [ ] Dependencies identified
- [ ] Red flags noted if present
- [ ] Notes capture important context

## Common Analysis Patterns

### Pattern: Client Inquiry
- **Priority:** Usually HIGH
- **Approval:** Usually YES (if new client)
- **Actions:** Research → Draft → Approve → Send

### Pattern: Routine Update
- **Priority:** MEDIUM
- **Approval:** NO
- **Actions:** Update → Log → Done

### Pattern: Payment Request
- **Priority:** Varies by amount
- **Approval:** YES if >$50
- **Actions:** Verify → Request Approval → Execute

### Pattern: File Organization
- **Priority:** LOW
- **Approval:** NO
- **Actions:** Categorize → File → Update index

---

**Last Updated:** 2026-01-07  
**Version:** 1.0  
**Category:** Analysis Skills