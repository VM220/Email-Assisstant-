# Architecture Documentation

## System Overview

The Email Productivity Agent is a prompt-driven application that processes emails using LLM technology. It follows a clean separation of concerns with distinct UI, backend services, and LLM integration layers.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                    Streamlit UI (app.py)                │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────┐  │
│  │  Inbox   │  │   Chat   │  │       Drafts         │  │
│  │  Viewer  │  │Interface │  │      Manager         │  │
│  └──────────┘  └──────────┘  └──────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              EmailAgent (agent.py)                      │
│  ┌──────────────────────────────────────────────────┐  │
│  │  • process_email()                               │  │
│  │  • generate_reply_draft()                        │  │
│  │  • chat_with_email()                             │  │
│  │  • general_inbox_query()                         │  │
│  └──────────────────────────────────────────────────┘  │
└───────┬──────────────────┬──────────────────┬──────────┘
        │                  │                  │
┌───────▼────────┐ ┌───────▼────────┐ ┌──────▼──────────┐
│ EmailService   │ │  LLMService    │ │ PromptManager   │
│ (email_        │ │  (llm_         │ │ (prompt_        │
│  service.py)   │ │   service.py)  │ │  manager.py)    │
├────────────────┤ ├────────────────┤ ├─────────────────┤
│• load_inbox()  │ │• categorize()  │ │• load_prompts() │
│• save_inbox()  │ │• extract_      │ │• save_prompts() │
│• get_email()   │ │  actions()     │ │• get_prompt()   │
│• update_email()│ │• generate_     │ │• update_prompt()│
│• load_drafts() │ │  reply()       │ │                 │
│• save_draft()  │ │• chat_query()  │ │                 │
└────────┬───────┘ └────────┬───────┘ └────────┬────────┘
         │                  │                  │
┌────────▼──────────────────▼──────────────────▼─────────┐
│                    Data Layer                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │mock_inbox.   │  │  prompts.    │  │  drafts.     │ │
│  │   json       │  │    json      │  │   json       │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
         │
┌────────▼─────────┐
│  OpenAI API      │
│  (GPT-3.5-turbo) │
└──────────────────┘
```

## Component Details

### 1. UI Layer (app.py)

**Technology**: Streamlit
**Responsibilities**:

- User interface rendering
- User input handling
- State management (session state)
- Display formatting

**Key Features**:

- Three-tab interface (Inbox, Chat, Drafts)
- Sidebar configuration panel
- Real-time updates
- Interactive data tables

### 2. Agent Layer (agent.py)

**Class**: `EmailAgent`
**Responsibilities**:

- Orchestrate email processing workflow
- Coordinate between services
- Business logic implementation

**Key Methods**:

```python
process_email(email_id)          # Categorize + extract actions
process_all_emails()             # Batch processing
generate_reply_draft(email_id)   # Create reply draft
chat_with_email(email_id, query) # Interactive Q&A
general_inbox_query(query)       # Inbox-wide queries
```

### 3. Service Layer

#### EmailService (email_service.py)

**Responsibilities**:

- Email data persistence
- CRUD operations for emails and drafts
- Data validation

**Storage Format**: JSON files

- `mock_inbox.json`: Email storage
- `drafts.json`: Draft storage

**Key Methods**:

```python
load_inbox()              # Load all emails
save_inbox(emails)        # Persist emails
get_email(email_id)       # Retrieve single email
update_email(id, updates) # Update email fields
save_draft(draft)         # Store new draft
```

#### LLMService (llm_service.py)

**Responsibilities**:

- OpenAI API integration
- Prompt construction
- Response parsing
- Error handling

**Key Methods**:

```python
generate_completion(prompt, content)  # Generic LLM call
categorize_email(prompt, email)       # Email categorization
extract_action_items(prompt, email)   # Action extraction
generate_reply(prompt, email)         # Reply generation
chat_query(query, context, prompts)   # Chat interface
```

**Configuration**:

- Model: GPT-3.5-turbo (configurable)
- Temperature: 0.3 (categorization), 0.7 (replies/chat)
- Max tokens: 500

#### PromptManager (prompt_manager.py)

**Responsibilities**:

- Prompt template storage
- Prompt CRUD operations
- Default prompt management

**Storage Format**: JSON file (`prompts.json`)

**Prompt Types**:

1. `categorization`: Email classification rules
2. `action_item`: Task extraction instructions
3. `auto_reply`: Reply generation guidelines

## Data Flow

### Email Processing Flow

```
1. User clicks "Process All Emails"
   ↓
2. UI calls agent.process_all_emails()
   ↓
3. Agent loads emails from EmailService
   ↓
4. For each email:
   a. Agent gets prompts from PromptManager
   b. Agent calls LLMService.categorize_email()
   c. LLMService sends request to OpenAI API
   d. Agent calls LLMService.extract_action_items()
   e. LLMService sends request to OpenAI API
   f. Agent updates email via EmailService
   ↓
5. Results returned to UI
   ↓
6. UI refreshes display
```

### Chat Interaction Flow

```
1. User types query in chat
   ↓
2. UI calls agent.chat_with_email(email_id, query)
   ↓
3. Agent retrieves email from EmailService
   ↓
4. Agent builds context (email + metadata)
   ↓
5. Agent gets prompts from PromptManager
   ↓
6. Agent calls LLMService.chat_query()
   ↓
7. LLMService constructs system prompt + user query
   ↓
8. LLMService sends to OpenAI API
   ↓
9. Response returned through layers
   ↓
10. UI displays in chat interface
```

### Draft Generation Flow

```
1. User clicks "Generate Reply"
   ↓
2. UI calls agent.generate_reply_draft(email_id)
   ↓
3. Agent retrieves email from EmailService
   ↓
4. Agent gets auto_reply prompt from PromptManager
   ↓
5. Agent calls LLMService.generate_reply()
   ↓
6. LLMService sends to OpenAI API
   ↓
7. Agent creates draft object with metadata
   ↓
8. Agent saves draft via EmailService
   ↓
9. Success message returned to UI
```

## Prompt-Driven Architecture

### Core Principle

All LLM behavior is controlled by user-editable prompts stored in `prompts.json`. This allows:

- Runtime behavior modification
- No code changes needed
- Easy experimentation
- Version control of prompts

### Prompt Structure

Each prompt is a string containing:

1. Task description
2. Rules and constraints
3. Output format specification
4. Examples (optional)

### Prompt Usage

```python
# Load prompts
prompts = prompt_manager.load_prompts()

# Use in LLM call
response = llm_service.generate_completion(
    prompt=prompts['categorization'],
    email_content=email_text
)
```

## State Management

### Session State (Streamlit)

```python
st.session_state = {
    'selected_email_id': int,      # Currently selected email
    'chat_history': list[dict]     # Chat message history
}
```

### Persistent State (JSON Files)

1. **Emails** (`mock_inbox.json`):

   - Email metadata
   - Processing results (category, action_items)

2. **Prompts** (`prompts.json`):

   - User-defined prompt templates

3. **Drafts** (`drafts.json`):
   - Generated reply drafts
   - Metadata and timestamps

## Error Handling

### Strategy

1. **Graceful Degradation**: Show error messages, don't crash
2. **User Feedback**: Clear error messages in UI
3. **Logging**: Print errors to console
4. **Defaults**: Fallback to safe defaults

### Implementation

```python
try:
    result = llm_service.categorize_email(prompt, email)
except Exception as e:
    st.error(f"Error: {str(e)}")
    result = "Uncategorized"
```

## Security Considerations

1. **No Auto-Send**: Drafts never sent automatically
2. **API Key**: Stored in environment variables
3. **Input Validation**: Email data validated before processing
4. **Error Messages**: Don't expose sensitive information

## Scalability Considerations

### Current Limitations

- Single-user application
- JSON file storage (not suitable for large datasets)
- Synchronous processing (blocks UI)

### Future Improvements

1. **Database**: Replace JSON with SQLite/PostgreSQL
2. **Async Processing**: Use background tasks for email processing
3. **Caching**: Cache LLM responses to reduce API calls
4. **Batch Processing**: Process multiple emails in single API call
5. **Real Email**: Integrate with IMAP/Gmail API

## Testing Strategy

### Manual Testing

Use `test_setup.py` to validate:

- Dependencies installed
- API key configured
- Data files present
- Backend services functional

### Integration Testing

Test complete workflows:

1. Load inbox → Process emails → View results
2. Select email → Chat → Generate reply
3. Edit prompts → Process → Verify behavior change

## Deployment

### Local Development

```bash
pip install -r requirements.txt
set OPENAI_API_KEY=your_key
streamlit run app.py
```

### Production Considerations

1. **Environment Variables**: Use proper secrets management
2. **Database**: Migrate from JSON to database
3. **Authentication**: Add user authentication
4. **Rate Limiting**: Implement API rate limiting
5. **Monitoring**: Add logging and monitoring

## Extension Points

### Adding New Features

1. **New Prompt Type**:

   - Add to `prompts.json`
   - Add method in `LLMService`
   - Add UI in `app.py`

2. **New Email Source**:

   - Extend `EmailService`
   - Add IMAP/API integration
   - Update UI for configuration

3. **New LLM Provider**:
   - Extend `LLMService`
   - Add provider-specific logic
   - Update configuration

## Code Quality

### Standards

- **PEP 8**: Python style guide
- **Docstrings**: All classes and methods documented
- **Type Hints**: Used where appropriate
- **Comments**: Explain complex logic

### Modularity

- Clear separation of concerns
- Single responsibility principle
- Minimal coupling between components
- Easy to test and extend
