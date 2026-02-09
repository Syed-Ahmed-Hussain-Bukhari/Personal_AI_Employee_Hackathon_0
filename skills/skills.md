cd /home/claude/ai-employee-complete && cat > skills/README.md << 'EOF'
# 🧠 Agent Skills

Skills are reusable capabilities for the AI Employee.

## Structure

```
skills/
├── email_drafting/
│   ├── SKILL.md
│   └── examples/
├── report_generation/
│   └── SKILL.md
└── README.md
```

## Available Skills

### Email Drafting
- Professional email composition
- Tone adjustment (formal/professional/friendly)
- Standard templates

### Report Generation
- Weekly business briefings
- Financial summaries
- Task completion reports

## Creating Skills

1. Create folder: `skills/skill_name/`
2. Add `SKILL.md` with:
   - Description
   - Usage instructions
   - Examples
   - Best practices

## Usage

Claude Code reads skills from this directory to improve task performance.
EOF
cat > skills/email_drafting_SKILL.md << 'EOFSKILL'
# Email Drafting Skill

## Description
Draft professional emails based on context.

## Usage

When drafting emails:

1. **Identify Context**
   - Who is the recipient?
   - What is the purpose?
   - What tone is appropriate?

2. **Structure**
   ```
   Subject: [Clear subject]
   
   [Greeting],
   
   [Purpose statement]
   
   [Main content]
   
   [Call to action]
   
   [Closing]
   ```

3. **Tone Guidelines**
   - **Formal:** Clients, executives, legal
   - **Professional:** Colleagues, vendors
   - **Friendly:** Known contacts

## Example

### Client Response
```
Subject: Re: Website Redesign Quote

Hi John,

Thank you for your interest.

Based on your requirements:
- Modern, professional design
- Mobile responsive
- Blog + contact forms
- SEO optimized

Investment: $3,500
Timeline: 4 weeks

Would you like to discuss?

Best regards,
[Name]
```

## Best Practices
- Clear subject lines
- Bullet points for lists
- Specific next steps
- Always request approval
EOFSKILL
echo "✅ Skills created"