# Email Productivity Agent

An intelligent, prompt-driven email productivity agent that categorizes emails, extracts action items, and drafts replies using LLM (Groq - FREE!).

## ✨ Features

- 📧 Email categorization (Important, Newsletter, Spam, To-Do)
- ✅ Action item extraction with deadlines
- ✉️ Auto-draft reply generation
- 💬 Interactive chat interface
- 🎨 Customizable prompt templates
- 🔒 Safe draft storage (no auto-sending)

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Get FREE Groq API Key

1. Go to **https://console.groq.com**
2. Sign up (no credit card required)
3. Create API key
4. Copy your key (starts with `gsk_...`)

### Step 3: Configure & Run

**Option A: Use .env file (Recommended)**

```bash
# Create .env file with:
echo GROQ_API_KEY=gsk_your_key_here > .env
echo LLM_PROVIDER=groq >> .env

# Run the app
.\run.bat
```

**Option B: Set environment variables**

```bash
# Windows PowerShell
$env:GROQ_API_KEY="gsk_your_key_here"
$env:LLM_PROVIDER="groq"

# Run the app
python -m streamlit run app.py
```

The app will open at **http://localhost:8501**

## 📖 Usage

### 1. Load Mock Inbox

- Click "Load Mock Inbox" in sidebar
- 15 sample emails will load

### 2. Process Emails

- Click "Process All Emails"
- Wait ~30 seconds
- Emails will be categorized automatically

### 3. Chat with Emails

- Go to "Email Agent Chat" tab
- Select an email
- Ask questions like:
  - "Summarize this email"
  - "What tasks do I need to do?"
  - "Draft a reply"

### 4. Generate Replies

- Select an email in Inbox tab
- Click "Generate Reply"
- View draft in Drafts tab
- Edit before sending

## 📁 Project Structure

```
email-agent/
├── app.py                    # Main Streamlit application
├── backend/
│   ├── agent.py             # Email processing orchestration
│   ├── email_service.py     # Email & draft storage
│   ├── llm_service.py       # LLM integration (Groq/OpenAI)
│   └── prompt_manager.py    # Prompt management
├── data/
│   ├── mock_inbox.json      # 15 sample emails
│   ├── prompts.json         # Prompt templates
│   └── drafts.json          # Draft storage
├── .env                     # Your API key (create this)
├── .env.example             # Environment template
├── run.bat                  # Easy startup script
└── requirements.txt         # Python dependencies
```

## 🎯 Commands

| Command                          | Purpose                 |
| -------------------------------- | ----------------------- |
| `.\run.bat`                      | Start the app (easiest) |
| `python -m streamlit run app.py` | Start directly          |
| `python test_setup.py`           | Validate setup          |

## 💡 Why Groq?

✅ **100% FREE** - No credit card required  
✅ **10x FASTER** - Than OpenAI  
✅ **EXCELLENT QUALITY** - Llama 3.3 70B  
✅ **GENEROUS LIMITS** - 30 requests/minute

See [GROQ_SETUP.md](GROQ_SETUP.md) for detailed setup.

## 🔧 Troubleshooting

### "GROQ_API_KEY not found"

Add your key to `.env` file:

```
GROQ_API_KEY=gsk_your_key_here
LLM_PROVIDER=groq
```

### "streamlit not found"

Use Python module syntax:

```bash
python -m streamlit run app.py
```

### "Model decommissioned"

Update to latest model in `backend/llm_service.py` (already set to `llama-3.3-70b-versatile`)

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for more solutions.

## 📚 Documentation

- **[GROQ_SETUP.md](GROQ_SETUP.md)** - Detailed Groq setup guide
- **[DEMO_GUIDE.md](DEMO_GUIDE.md)** - Demo walkthrough
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture
- **[FAQ.md](FAQ.md)** - Frequently asked questions
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Problem solving

## 🎬 Demo Scenario

1. Load 15 sample emails
2. Process all emails (~30 seconds)
3. View categorized emails
4. Chat: "Show me all urgent emails"
5. Generate reply for a meeting request
6. Edit and review draft

## 🔒 Safety Features

- ✅ Drafts never sent automatically
- ✅ All replies stored for review
- ✅ API key in environment variables
- ✅ Graceful error handling

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **LLM**: Groq (Llama 3.3 70B) - FREE
- **Storage**: JSON files

## 📝 License

This is a demonstration project for educational purposes.

## 🙏 Support

- **Setup Issues**: See [GROQ_SETUP.md](GROQ_SETUP.md)
- **Questions**: Check [FAQ.md](FAQ.md)
- **Problems**: See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

**Get started now!** Get your free Groq key at https://console.groq.com 🚀
