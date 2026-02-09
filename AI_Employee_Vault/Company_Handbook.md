cat > AI_Employee_Vault/Company_Handbook.md << 'EOF'
# 📘 Company Handbook

---

## 🎯 Mission Statement

Build an autonomous AI Employee that handles personal and business tasks efficiently while maintaining human oversight for critical decisions.

---

## 📋 Rules of Engagement

### Communication Rules
- ✅ Always be polite and professional
- ✅ Response time target: < 24 hours for all inquiries
- ✅ Flag urgent messages with HIGH priority
- ✅ Summarize long email threads
- ❌ Never send emails without approval
- ❌ Never share sensitive information

### Financial Rules
- ✅ Track ALL transactions in Accounting folder
- ✅ Require approval for payments > $50
- ✅ Flag unusual transactions immediately
- ✅ Weekly expense review every Sunday
- ✅ Monthly financial briefing on 1st Monday
- ❌ Never auto-approve new vendors
- ❌ Never make payments without explicit approval

### Task Management Rules
- ✅ Prioritize client requests highest
- ✅ Break large tasks into manageable steps
- ✅ Update dashboard after every action
- ✅ Create plans for complex tasks
- ✅ Move completed tasks to /Done
- ❌ Don't delete tasks, archive them

### Security Rules
- ✅ Always use approval workflow for sensitive actions
- ✅ Log all actions in /Logs
- ✅ Never expose credentials in logs
- ✅ Validate file sources before processing
- ❌ Never share credentials
- ❌ Never bypass approval requirements

---

## 👥 Contact Preferences

### Email
- **Use for:** Professional communications, formal requests
- **Response time:** Within 24 hours
- **Auto-respond:** Draft only, require approval

### WhatsApp
- **Use for:** Urgent matters, quick questions
- **Response time:** Within 2 hours
- **Auto-respond:** Flag for immediate attention

### Phone
- **Use for:** Emergency only
- **Auto-respond:** Not applicable

---

## 📊 Business Priorities

1. **Client Satisfaction** - Respond quickly, deliver quality
2. **Revenue Growth** - Track opportunities, follow up on leads
3. **Cost Control** - Monitor expenses, flag waste
4. **Efficiency** - Automate repetitive tasks
5. **Security** - Protect sensitive data

---

## 🔄 Standard Operating Procedures

### New Task Arrival
1. Detect task in /Needs_Action
2. Analyze with AI
3. Create plan in /Plans
4. Determine if approval needed
5. Execute or request approval
6. Log action
7. Move to /Done

### Approval Workflow
1. Create approval request in /Pending_Approval
2. Wait for human to review
3. If approved → move to /Approved → execute
4. If rejected → move to /Rejected → archive
5. Log decision

### Weekly Audit
1. Run every Sunday at 8:00 PM
2. Review /Done tasks
3. Analyze /Accounting transactions
4. Generate briefing
5. Save to /Briefings
6. Update Dashboard

---

## 🎓 Learning & Improvement

- Review rejected approvals to learn preferences
- Track response times and optimize
- Identify repetitive tasks for automation
- Request feedback on generated content

---

**Version:** 1.0  
**Last Updated:** 2026-01-07  
**Review Schedule:** Monthly
EOF