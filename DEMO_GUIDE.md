# Demo Guide - Email Productivity Agent

This guide walks you through demonstrating all key features of the Email Productivity Agent.

## Pre-Demo Setup (2 minutes)

1. Ensure your OpenAI API key is set:

   ```bash
   set OPENAI_API_KEY=your_key_here
   ```

2. Start the application:

   ```bash
   streamlit run app.py
   ```

3. The app opens at `http://localhost:8501`

## Demo Script (8 minutes)

### Part 1: Loading & Configuration (2 min)

**Action**: Click "Load Mock Inbox" button in sidebar

- **Show**: 15 diverse emails loaded
- **Explain**: Mock inbox includes meetings, newsletters, spam, tasks, and urgent items

**Action**: Open "Prompt Configuration" expanders in sidebar

- **Show**: Three customizable prompts:
  - Categorization (Important, Newsletter, Spam, To-Do)
  - Action Item Extraction (JSON format with tasks/deadlines)
  - Auto-Reply Generation (context-aware responses)
- **Explain**: All agent behavior is driven by these user-editable prompts

**Action**: Modify categorization prompt (optional)

- Example: Add a new category like "Personal"
- Click "Save Prompts"
- **Show**: Prompts persist across sessions

### Part 2: Email Processing (2 min)

**Action**: Click "Process All Emails" button

- **Show**: Processing spinner
- **Wait**: ~30-60 seconds for LLM to process all emails
- **Result**: All emails now have categories

**Action**: Navigate to "Inbox" tab

- **Show**: Table view with categories populated
- **Point out**: Different categories assigned:
  - Meeting requests → "To-Do"
  - Newsletters → "Newsletter"
  - Suspicious emails → "Spam"
  - Urgent items → "Important"

**Action**: Select Email ID 1 (Q4 Planning Meeting)

- **Show**: Full email details
- **Show**: Category: "To-Do"
- **Show**: Action items extracted:
  - Task: "Confirm availability for Tuesday 2 PM meeting"
  - Task: "Send department goals for review"
  - Deadlines shown if mentioned

### Part 3: Email Agent Chat (2 min)

**Action**: Navigate to "Email Agent Chat" tab

**Demo Query 1**: Select "Specific Email" → Choose Email ID 1

- **Type**: "Summarize this email"
- **Show**: Agent provides concise summary of meeting request

**Demo Query 2**: Same email

- **Type**: "What tasks do I need to do?"
- **Show**: Agent lists extracted action items

**Demo Query 3**: Switch to "General Inbox"

- **Type**: "Show me all urgent emails"
- **Show**: Agent identifies Important/To-Do emails from inbox

**Demo Query 4**: General inbox

- **Type**: "How many newsletters did I receive?"
- **Show**: Agent counts and lists newsletter emails

### Part 4: Draft Generation (2 min)

**Action**: Return to "Inbox" tab

**Action**: Select Email ID 1 (meeting request)

- Click "Generate Reply" button
- **Show**: Processing spinner
- **Result**: "Reply draft created!" message

**Action**: Navigate to "Drafts" tab

- **Show**: New draft appears
- **Expand**: Draft #1
- **Show**:
  - To: john.smith@company.com
  - Subject: Re: Q4 Planning Meeting - Need Your Input
  - Body: Professional reply asking for agenda and confirming availability
  - Timestamp of creation
  - Metadata showing original category and action items

**Action**: Edit the draft body

- **Type**: Add custom text like "Looking forward to discussing Q4 goals."
- **Explain**: Drafts are editable and stored locally
- **Emphasize**: Never sent automatically - user maintains full control

**Action**: Generate another draft

- Select Email ID 5 (Training reminder)
- Click "Generate Reply"
- **Show**: Different reply style based on email type

## Key Points to Emphasize

1. **Prompt-Driven**: All behavior controlled by user-editable prompts
2. **Safe**: Drafts never sent automatically
3. **Flexible**: Works with any email type
4. **Interactive**: Chat interface for email queries
5. **Structured**: Clear separation of concerns (UI, backend, LLM)

## Common Questions & Answers

**Q**: Can I use my real email?
**A**: Currently uses mock inbox, but architecture supports real email integration via IMAP/API

**Q**: What LLM does it use?
**A**: OpenAI GPT-3.5-turbo by default, configurable in code

**Q**: How are prompts stored?
**A**: JSON file in `data/prompts.json`, easily version-controlled

**Q**: Can I add custom categories?
**A**: Yes! Edit the categorization prompt to include new categories

**Q**: What happens if LLM fails?
**A**: Graceful error handling - shows error message, doesn't crash

## Advanced Demo (Optional)

### Custom Prompt Example

1. Edit categorization prompt to add "Personal" category
2. Add rule: "Personal: emails from friends or family"
3. Save prompts
4. Process emails again
5. Show how behavior changes based on new prompt

### Batch Operations

1. Show filtering by category
2. Demonstrate processing specific email types
3. Show action item aggregation across all To-Do emails

## Troubleshooting

- **No API key**: Set `OPENAI_API_KEY` environment variable
- **Slow processing**: Normal for 15 emails, ~2-3 seconds each
- **Empty inbox**: Click "Load Mock Inbox" button
- **Prompts not saving**: Check file permissions in `data/` folder
