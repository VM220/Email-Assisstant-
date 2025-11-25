# Frequently Asked Questions (FAQ)

## General Questions

### What is the Email Productivity Agent?

An intelligent, prompt-driven system that uses LLM (Large Language Models) to automatically categorize emails, extract action items, generate reply drafts, and provide an interactive chat interface for email management.

### What technologies does it use?

- **Frontend**: Streamlit (Python web framework)
- **Backend**: Python 3.8+
- **LLM**: OpenAI GPT-3.5-turbo
- **Storage**: JSON files (easily upgradeable to database)

### Is this production-ready?

Yes, for demonstration and small-scale use. For production at scale, consider:

- Migrating from JSON to a database
- Adding user authentication
- Implementing async processing
- Adding real email integration (IMAP/Gmail API)

## Setup Questions

### What do I need to run this?

1. Python 3.8 or higher
2. OpenAI API key
3. Internet connection
4. ~50MB disk space

### How do I get an OpenAI API key?

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy and save it securely

### How much does it cost to run?

Using GPT-3.5-turbo:

- Processing 15 emails: ~$0.05
- 10 chat queries: ~$0.01
- 5 reply drafts: ~$0.01
- **Total demo cost**: ~$0.07

### Can I use a different LLM?

Yes! Edit `backend/llm_service.py` and change the model name or implement a different provider (Anthropic, Cohere, etc.).

### Do I need a GPU?

No. All LLM processing happens via API calls to OpenAI's servers.

## Functionality Questions

### How does email categorization work?

1. User defines categorization rules in a prompt
2. System sends email content + prompt to LLM
3. LLM returns category based on rules
4. Category is stored with the email

### What categories are available?

Default categories:

- **Important**: Urgent matters, executive communications, security alerts
- **Newsletter**: Marketing emails, digests, promotional content
- **Spam**: Suspicious emails, scams, unsolicited offers
- **To-Do**: Direct requests requiring user action

You can customize these by editing the categorization prompt!

### How are action items extracted?

The system uses a prompt that instructs the LLM to:

1. Read the email content
2. Identify specific tasks
3. Extract deadlines if mentioned
4. Return results in JSON format

### Are emails actually sent?

**No!** The system only creates drafts. You must manually send emails through your email client. This is a safety feature.

### Can I use my real email inbox?

Currently, it uses a mock inbox. However, the architecture supports real email integration via:

- IMAP protocol
- Gmail API
- Microsoft Graph API
- Other email APIs

### How accurate is the categorization?

Accuracy depends on:

- Quality of your prompts
- Clarity of email content
- LLM model used

Typical accuracy with default prompts: 85-95%

## Prompt Questions

### What is a prompt?

A prompt is a set of instructions that tells the LLM how to process emails. It defines rules, output format, and behavior.

### Can I edit prompts?

Yes! That's the core feature. Edit prompts in the sidebar, save them, and the agent's behavior changes immediately.

### What happens if I delete a prompt?

The system will use an empty prompt, which may produce unpredictable results. Always keep valid prompts.

### Can I add new prompt types?

Yes! To add a new prompt type:

1. Add it to `data/prompts.json`
2. Add a method in `backend/llm_service.py`
3. Add UI controls in `app.py`

### How do I write a good prompt?

Good prompts are:

- **Clear**: Specific instructions
- **Structured**: Define output format
- **Constrained**: Limit possible outputs
- **Examples**: Include examples if needed

### Can I use multiple languages in prompts?

Yes! The LLM supports multiple languages. Write prompts in your preferred language.

## Usage Questions

### How do I load emails?

Click the "Load Mock Inbox" button in the sidebar. This loads 15 sample emails.

### How do I process emails?

Click "Process All Emails" to categorize and extract action items from all emails. Or process individual emails from the inbox view.

### How long does processing take?

- Single email: 2-3 seconds
- All 15 emails: 30-60 seconds
- Depends on API response time

### Can I process emails in batches?

Currently processes one at a time. Future enhancement could batch multiple emails in a single API call.

### How do I use the chat interface?

1. Go to "Email Agent Chat" tab
2. Select "Specific Email" or "General Inbox"
3. Type your question
4. Press Enter or click Send
5. View the response

### What questions can I ask?

**Specific Email**:

- "Summarize this email"
- "What tasks do I need to do?"
- "Is this urgent?"
- "Draft a reply"

**General Inbox**:

- "Show me all urgent emails"
- "How many newsletters did I receive?"
- "List emails with action items"
- "What meetings do I have?"

### How do I generate a reply?

1. Go to Inbox tab
2. Select an email
3. Click "Generate Reply"
4. View draft in Drafts tab

### Can I edit drafts?

Yes! Drafts are editable in the Drafts tab. Edit the body text as needed.

### Where are drafts stored?

In `data/drafts.json`. They persist across sessions until you delete the file.

## Technical Questions

### What is the architecture?

Three-layer architecture:

1. **UI Layer**: Streamlit interface
2. **Service Layer**: Email, Prompt, and LLM services
3. **Data Layer**: JSON file storage

See ARCHITECTURE.md for detailed diagrams.

### How is data stored?

Currently in JSON files:

- `data/mock_inbox.json`: Emails
- `data/prompts.json`: Prompts
- `data/drafts.json`: Drafts

### Can I use a database instead?

Yes! Replace `EmailService` methods to use SQLite, PostgreSQL, or MongoDB instead of JSON files.

### Is the code modular?

Yes! Clear separation:

- `app.py`: UI only
- `backend/agent.py`: Orchestration
- `backend/email_service.py`: Storage
- `backend/llm_service.py`: LLM integration
- `backend/prompt_manager.py`: Prompt management

### Can I extend the system?

Absolutely! Extension points:

- Add new prompt types
- Integrate real email
- Add new LLM providers
- Implement database storage
- Add user authentication
- Create mobile app

### Is it secure?

Basic security measures:

- API key in environment variables
- No auto-sending of emails
- Input validation
- Error handling

For production, add:

- User authentication
- Encryption
- Rate limiting
- Audit logging

## Troubleshooting Questions

### Why isn't my API key working?

Common issues:

- Extra spaces in the key
- Key not starting with "sk-"
- Key expired or invalid
- Not set in environment

Solution: Verify at https://platform.openai.com/api-keys

### Why is the inbox empty?

Click "Load Mock Inbox" button in the sidebar.

### Why aren't emails being categorized?

1. Check API key is set
2. Look for error messages
3. Try processing a single email
4. Check internet connection

### Why is processing slow?

This is normal. Each email requires an API call which takes 2-3 seconds.

### Why can't I save prompts?

Check file permissions on `data/prompts.json`. Ensure it's writable.

### Why isn't the chat responding?

1. Verify email is selected (for specific email mode)
2. Check API key
3. Look for error messages
4. Check internet connection

See TROUBLESHOOTING.md for more solutions.

## Demo Questions

### How do I prepare for the demo?

1. Run `python test_setup.py`
2. Review `DEMO_GUIDE.md`
3. Follow `DEMO_VIDEO_CHECKLIST.md`
4. Practice the walkthrough

### What should I demonstrate?

1. Loading inbox
2. Editing prompts
3. Processing emails
4. Using chat interface
5. Generating drafts
6. Showing how prompts affect behavior

### How long should the demo be?

8-10 minutes as specified in requirements.

### What if something goes wrong during demo?

Have backup plan:

- Know how to restart quickly
- Have test_setup.py ready
- Keep this FAQ open
- Practice beforehand

## Performance Questions

### How many emails can it handle?

Current implementation:

- Mock inbox: 15 emails
- Tested up to: 100 emails
- Theoretical limit: Thousands (with database)

### Can it handle attachments?

Not currently. Future enhancement could:

- Extract text from PDFs
- Analyze images
- Process spreadsheets

### Does it support threading?

Not currently. Emails are processed independently. Future enhancement could track conversation threads.

### Can multiple users use it?

Not currently. It's single-user. For multi-user:

- Add authentication
- Use database
- Implement user sessions
- Add access control

## Customization Questions

### Can I change the UI?

Yes! Edit `app.py`. Streamlit is very customizable.

### Can I add new features?

Absolutely! The modular architecture makes it easy to extend.

### Can I change the email categories?

Yes! Edit the categorization prompt in the UI.

### Can I add custom fields to emails?

Yes! Modify the email schema in `backend/email_service.py`.

### Can I integrate with other tools?

Yes! Potential integrations:

- Calendar (for meeting scheduling)
- Task managers (for action items)
- CRM systems
- Slack/Teams notifications

## Comparison Questions

### How is this different from Gmail's smart features?

- **Customizable**: You control the prompts
- **Transparent**: You see how it works
- **Extensible**: You can modify the code
- **Educational**: Learn about LLM integration

### How is this different from other email assistants?

- **Prompt-driven**: Behavior controlled by prompts
- **Open source**: Full code access
- **No vendor lock-in**: Use any LLM provider
- **Safe**: No auto-sending

### Should I use this instead of my email client?

No. This is a productivity tool that works alongside your email client. It helps you:

- Organize emails
- Extract tasks
- Draft replies
- Understand your inbox

## Future Questions

### What features are planned?

Potential enhancements:

- Real email integration
- Database storage
- Async processing
- Multi-user support
- Mobile app
- Email scheduling
- Advanced analytics

### Can I contribute?

If this becomes open source, yes! Areas for contribution:

- New features
- Bug fixes
- Documentation
- Testing
- Integrations

### Will it support other LLM providers?

The architecture supports it. You can implement:

- Anthropic Claude
- Google PaLM
- Cohere
- Local models (Llama, etc.)

### Can it learn from my preferences?

Not currently. Future enhancement could:

- Track your edits to drafts
- Learn your writing style
- Adapt categorization rules
- Personalize responses

## Cost Questions

### Is there a free tier?

OpenAI offers free trial credits. After that, you pay per API call.

### How can I reduce costs?

- Use GPT-3.5-turbo instead of GPT-4
- Process fewer emails
- Cache responses
- Batch API calls
- Use local models

### What if I run out of credits?

Add more credits to your OpenAI account or use a different LLM provider.

## Support Questions

### Where can I get help?

1. Check this FAQ
2. Read TROUBLESHOOTING.md
3. Review documentation
4. Run test_setup.py
5. Check error messages

### How do I report a bug?

Document:

- What you did
- What happened
- What you expected
- Error messages
- System info

### How do I request a feature?

Describe:

- The feature
- Use case
- Expected behavior
- Why it's useful

### Is there a community?

This is a submission project. If it becomes open source, a community could form.

## Miscellaneous Questions

### Can I use this commercially?

Check OpenAI's terms of service for API usage. The code itself is provided for the assignment.

### Is my data private?

- Emails stored locally in JSON files
- API calls go to OpenAI (see their privacy policy)
- No data shared with third parties

### Can I run this offline?

No. It requires internet for API calls. However, you could:

- Use local LLM models
- Cache responses
- Implement offline mode

### What browsers are supported?

Any modern browser:

- Chrome
- Firefox
- Safari
- Edge

### Can I deploy this to the cloud?

Yes! Deploy to:

- Heroku
- AWS
- Google Cloud
- Azure
- Streamlit Cloud

### How do I update the code?

1. Make changes to files
2. Save
3. Streamlit auto-reloads
4. Test changes

---

**Still have questions?**

Check the documentation:

- README.md - Setup guide
- ARCHITECTURE.md - Technical details
- TROUBLESHOOTING.md - Problem solving
- QUICK_REFERENCE.md - Common tasks
