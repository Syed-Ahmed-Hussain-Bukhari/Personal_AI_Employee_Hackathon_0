# Personal AI Employee - Bronze Tier

A local-first AI Employee powered by Gemini API and Obsidian.

## Features (Bronze Tier)
- ✅ Obsidian vault for knowledge management
- ✅ File system watcher for automatic task detection
- ✅ Gemini-powered task analysis and planning
- ✅ Automatic dashboard updates
- ✅ Dry-run mode for safe testing

## Setup

### 1. Get Gemini API Key
1. Go to https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy the key

### 2. Configure Environment
```bash
# Copy .env file and add your API key
# Edit .env and replace with your actual key
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. Install Dependencies
```bash
# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Dependencies should already be installed
# If not, run:
pip install -r requirements.txt
```

## Usage

### Quick Test
```bash
# Create a test task
python create_test_data.py

# Run single processing cycle
python main.py --test

# Check results in AI_Employee_Vault/
```

### Continuous Mode
```bash
# Run AI Employee continuously
python main.py --continuous

# In another terminal, test by dropping files:
# 1. Copy any file to ./drop_folder/
# 2. Watch the AI Employee process it
```

### Manual Processing
```bash
# Run orchestrator once
python orchestrator.py

# Run continuously
python orchestrator.py --continuous
```

## Project Structure
```
ai-employee-project/
├── AI_Employee_Vault/      # Obsidian vault
│   ├── Needs_Action/       # Tasks to process
│   ├── Plans/              # Generated plans
│   ├── Done/               # Completed tasks
│   ├── Dashboard.md        # Main dashboard
│   └── Company_Handbook.md
├── watchers/               # Watcher scripts
├── config/                 # Configuration
├── drop_folder/            # Drop files here
├── main.py                 # Main entry point
├── orchestrator.py         # Task orchestrator
└── .env                    # API keys (never commit!)
```

## Safety Features
- **Dry Run Mode**: Test without taking real actions
- **Local First**: All data stays on your machine
- **Approval Workflow**: Sensitive actions require approval

## Next Steps (Silver/Gold Tier)
- [ ] Add Gmail watcher
- [ ] Add WhatsApp integration
- [ ] Add MCP servers for actions
- [ ] Implement approval workflow
- [ ] Add business audit reports

## Troubleshooting

### "No module named 'google.generativeai'"
```bash
pip install google-generativeai
```

### "API key not found"
Check that your .env file has GEMINI_API_KEY set correctly.

### File watcher not triggering
Make sure ./drop_folder exists and you're copying (not moving) files into it.

## License
MIT - Educational purposes for Panaversity Hackathon
```

**Step 17: Create Requirements File**

Create `requirements.txt`:
```
google-generativeai>=0.3.0
python-dotenv>=1.0.0
watchdog>=3.0.0
schedule>=1.2.0