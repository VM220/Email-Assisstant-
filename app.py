"""
Email Productivity Agent - Main Streamlit Application
"""
import streamlit as st
import pandas as pd
from backend.agent import EmailAgent
from backend.email_service import EmailService
from backend.prompt_manager import PromptManager
import json

# Page configuration
st.set_page_config(
    page_title="Email Productivity Agent",
    page_icon="📧",
    layout="wide"
)

# Initialize services
@st.cache_resource
def init_services():
    return {
        'agent': EmailAgent(),
        'email_service': EmailService(),
        'prompt_manager': PromptManager()
    }

services = init_services()

# Session state initialization
if 'selected_email_id' not in st.session_state:
    st.session_state.selected_email_id = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Title
st.title("📧 Email Productivity Agent")
st.markdown("*Intelligent, prompt-driven email management*")

# Sidebar - Prompt Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Load Mock Inbox
    if st.button("🔄 Load Mock Inbox", use_container_width=True):
        emails = services['email_service'].load_inbox()
        st.success(f"Loaded {len(emails)} emails")
    
    # Process All Emails
    if st.button("⚡ Process All Emails", use_container_width=True):
        with st.spinner("Processing emails..."):
            try:
                results = services['agent'].process_all_emails()
                st.success(f"Processed {len(results)} emails")
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    st.divider()
    
    # Prompt Configuration
    st.subheader("📝 Prompt Configuration")
    
    prompts = services['prompt_manager'].load_prompts()
    
    with st.expander("Categorization Prompt", expanded=False):
        cat_prompt = st.text_area(
            "Edit categorization prompt",
            value=prompts.get('categorization', ''),
            height=150,
            key='cat_prompt'
        )
    
    with st.expander("Action Item Prompt", expanded=False):
        action_prompt = st.text_area(
            "Edit action item prompt",
            value=prompts.get('action_item', ''),
            height=150,
            key='action_prompt'
        )
    
    with st.expander("Auto-Reply Prompt", expanded=False):
        reply_prompt = st.text_area(
            "Edit auto-reply prompt",
            value=prompts.get('auto_reply', ''),
            height=150,
            key='reply_prompt'
        )
    
    if st.button("💾 Save Prompts", use_container_width=True):
        updated_prompts = {
            'categorization': cat_prompt,
            'action_item': action_prompt,
            'auto_reply': reply_prompt
        }
        if services['prompt_manager'].save_prompts(updated_prompts):
            st.success("Prompts saved!")
            st.cache_resource.clear()
        else:
            st.error("Failed to save prompts")

# Main content area - Tabs
tab1, tab2, tab3 = st.tabs(["📥 Inbox", "💬 Email Agent Chat", "📝 Drafts"])

# Tab 1: Inbox View
with tab1:
    st.header("Inbox")
    
    emails = services['email_service'].load_inbox()
    
    if not emails:
        st.info("No emails in inbox. Click 'Load Mock Inbox' to get started.")
    else:
        # Create DataFrame for display
        df_data = []
        for email in emails:
            df_data.append({
                'ID': email['id'],
                'From': email['sender'],
                'Subject': email['subject'],
                'Time': email['timestamp'],
                'Category': email.get('category', 'Uncategorized')
            })
        
        df = pd.DataFrame(df_data)
        
        # Display inbox table
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
        
        # Email detail view
        st.divider()
        st.subheader("Email Details")
        
        email_id = st.number_input(
            "Select Email ID to view",
            min_value=1,
            max_value=len(emails),
            value=1,
            step=1
        )
        
        selected_email = services['email_service'].get_email(email_id)
        
        if selected_email:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**From:** {selected_email['sender']}")
                st.markdown(f"**Subject:** {selected_email['subject']}")
                st.markdown(f"**Time:** {selected_email['timestamp']}")
                st.markdown("**Body:**")
                st.text_area("Email Body", value=selected_email['body'], height=200, disabled=True, label_visibility="collapsed")
            
            with col2:
                st.markdown(f"**Category:** {selected_email.get('category', 'Not categorized')}")
                
                if selected_email.get('action_items'):
                    st.markdown("**Action Items:**")
                    action_items = selected_email['action_items']
                    if isinstance(action_items, dict) and 'tasks' in action_items:
                        for task in action_items['tasks']:
                            st.markdown(f"- {task.get('task', 'N/A')}")
                            if task.get('deadline'):
                                st.markdown(f"  *Deadline: {task['deadline']}*")
                    else:
                        st.json(action_items)
                
                # Action buttons
                if st.button("🔄 Process This Email", key=f"process_{email_id}"):
                    with st.spinner("Processing..."):
                        try:
                            result = services['agent'].process_email(email_id)
                            st.success("Email processed!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                
                if st.button("✉️ Generate Reply", key=f"reply_{email_id}"):
                    with st.spinner("Generating reply..."):
                        try:
                            draft = services['agent'].generate_reply_draft(email_id)
                            st.success("Reply draft created!")
                            st.info("View in Drafts tab")
                        except Exception as e:
                            st.error(f"Error: {str(e)}")

# Tab 2: Email Agent Chat
with tab2:
    st.header("Email Agent Chat")
    st.markdown("Ask questions about your emails or request actions")
    
    # Email selection for context
    emails = services['email_service'].load_inbox()
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        query_type = st.radio(
            "Query Type",
            ["Specific Email", "General Inbox"],
            horizontal=True
        )
    
    with col2:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()
    
    if query_type == "Specific Email":
        email_id = st.selectbox(
            "Select Email",
            options=[e['id'] for e in emails],
            format_func=lambda x: f"ID {x}: {next((e['subject'] for e in emails if e['id'] == x), '')}"
        )
        st.session_state.selected_email_id = email_id
    else:
        st.session_state.selected_email_id = None
    
    # Chat interface
    st.divider()
    
    # Display chat history
    for msg in st.session_state.chat_history:
        with st.chat_message(msg['role']):
            st.markdown(msg['content'])
    
    # Chat input
    user_query = st.chat_input("Ask about emails...")
    
    if user_query:
        # Add user message to history
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_query
        })
        
        # Generate response
        with st.spinner("Thinking..."):
            try:
                if st.session_state.selected_email_id:
                    response = services['agent'].chat_with_email(
                        st.session_state.selected_email_id,
                        user_query
                    )
                else:
                    response = services['agent'].general_inbox_query(user_query)
                
                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': response
                })
                st.rerun()
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Tab 3: Drafts
with tab3:
    st.header("Email Drafts")
    st.markdown("*All drafts are stored locally and never sent automatically*")
    
    drafts = services['email_service'].load_drafts()
    
    if not drafts:
        st.info("No drafts yet. Generate replies from the Inbox tab.")
    else:
        for draft in drafts:
            with st.expander(f"Draft #{draft['id']}: {draft['subject']}", expanded=False):
                st.markdown(f"**To:** {draft['to']}")
                st.markdown(f"**Subject:** {draft['subject']}")
                st.markdown(f"**Created:** {draft['created_at']}")
                
                # Editable body
                edited_body = st.text_area(
                    "Body",
                    value=draft['body'],
                    height=200,
                    key=f"draft_{draft['id']}"
                )
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📋 Copy to Clipboard", key=f"copy_{draft['id']}"):
                        st.info("Copy functionality requires browser extension")
                
                with col2:
                    st.markdown("*Draft ready for manual sending*")
                
                # Show metadata
                if draft.get('metadata'):
                    with st.expander("Metadata"):
                        st.json(draft['metadata'])

# Footer
st.divider()
st.markdown("*Email Productivity Agent - Powered by LLM*")
