# Troubleshooting Guide

## Common Issues and Solutions

### Installation Issues

#### Issue: "pip: command not found"

**Solution**:

```bash
# Ensure Python is installed
python --version

# If Python is installed but pip isn't working
python -m pip install -r requirements.txt
```

#### Issue: "Permission denied" when installing packages

**Solution**:

```bash
# Use --user flag
pip install --user -r requirements.txt

# Or create virtual environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### Issue: Package installation fails

**Solution**:

```bash
# Update pip first
python -m pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

### API Key Issues

#### Issue: "OPENAI_API_KEY not found"

**Solution**:

```bash
# Windows Command Prompt
set OPENAI_API_KEY=your_key_here

# Windows PowerShell
$env:OPENAI_API_KEY="your_key_here"

# Or create .env file
echo OPENAI_API_KEY=your_key_here > .env
```

#### Issue: "Invalid API key"

**Solution**:

1. Verify your API key at https://platform.openai.com/api-keys
2. Ensure no extra spaces in the key
3. Check that key starts with "sk-"
4. Verify key has not expired

#### Issue: API key works in terminal but not in app

**Solution**:

```bash
# Restart the Streamlit app after setting the key
# Press Ctrl+C to stop
# Set the key again
set OPENAI_API_KEY=your_key_here
# Restart
streamlit run app.py
```

### Application Startup Issues

#### Issue: "streamlit: command not found"

**Solution**:

```bash
# Install streamlit explicitly
pip install streamlit

# Or run with python -m
python -m streamlit run app.py
```

#### Issue: "ModuleNotFoundError: No module named 'backend'"

**Solution**:

```bash
# Ensure you're in the project root directory
cd path\to\email-agent

# Verify backend/__init__.py exists
dir backend\__init__.py

# Run from project root
streamlit run app.py
```

#### Issue: "Port 8501 already in use"

**Solution**:

```bash
# Use a different port
streamlit run app.py --server.port 8502

# Or kill the existing process
# Windows: Find and kill the process using port 8501
netstat -ano | findstr :8501
taskkill /PID <process_id> /F
```

### Data File Issues

#### Issue: "FileNotFoundError: data/mock_inbox.json"

**Solution**:

```bash
# Verify data directory exists
dir data

# If missing, create it
mkdir data

# Verify files exist
dir data\mock_inbox.json
dir data\prompts.json
dir data\drafts.json
```

#### Issue: "JSON decode error"

**Solution**:

1. Check if JSON files are valid
2. Restore from backup or recreate
3. Ensure files are not empty
4. Check for trailing commas in JSON

```bash
# Validate JSON (if you have Python)
python -m json.tool data/mock_inbox.json
```

### Processing Issues

#### Issue: "Processing takes too long"

**Cause**: Normal - LLM API calls take 2-3 seconds each
**Solution**:

- Be patient (15 emails = ~30-60 seconds)
- Process single emails instead of all at once
- Check internet connection

#### Issue: "Error: Rate limit exceeded"

**Solution**:

```
Wait a few minutes and try again
OpenAI has rate limits on API calls
Consider upgrading your OpenAI plan
Process fewer emails at once
```

#### Issue: "Error: Insufficient quota"

**Solution**:

```
Add credits to your OpenAI account
Check your usage at platform.openai.com
Verify your billing information
```

### UI Issues

#### Issue: "Inbox shows no emails"

**Solution**:

1. Click "Load Mock Inbox" button in sidebar
2. Check if data/mock_inbox.json exists
3. Verify JSON file is not empty
4. Refresh the page (Ctrl+R)

#### Issue: "Categories not showing after processing"

**Solution**:

1. Check API key is set correctly
2. Look for error messages in UI
3. Check terminal/console for errors
4. Try processing a single email first

#### Issue: "Chat not responding"

**Solution**:

1. Verify email is selected
2. Check API key is valid
3. Look for error messages
4. Try refreshing the page

#### Issue: "Drafts not appearing"

**Solution**:

1. Navigate to "Drafts" tab
2. Check if data/drafts.json exists
3. Verify draft was created (success message)
4. Refresh the page

### Prompt Configuration Issues

#### Issue: "Prompts not saving"

**Solution**:

```bash
# Check file permissions
# Ensure data/prompts.json is writable

# Windows: Check file properties
attrib data\prompts.json

# If read-only, remove the attribute
attrib -r data\prompts.json
```

#### Issue: "Behavior doesn't change after editing prompts"

**Solution**:

1. Click "Save Prompts" button
2. Wait for success message
3. Process emails again (not just refresh)
4. Clear cache: Settings → Clear Cache

### Performance Issues

#### Issue: "App is slow or unresponsive"

**Solution**:

1. Close other browser tabs
2. Restart the Streamlit app
3. Clear browser cache
4. Check internet connection speed

#### Issue: "Memory error"

**Solution**:

```bash
# Restart the application
# Process fewer emails at once
# Close other applications
```

### Validation Script Issues

#### Issue: "test_setup.py fails"

**Solution**:

```bash
# Run with verbose output
python test_setup.py

# Check which test fails
# Fix the specific issue reported
# Common fixes:
# - Install missing packages
# - Set API key
# - Create missing data files
```

### Browser Issues

#### Issue: "Page not loading"

**Solution**:

1. Check if app is running (look for "You can now view..." message)
2. Try different browser
3. Clear browser cache
4. Try incognito/private mode
5. Check firewall settings

#### Issue: "Styles not loading correctly"

**Solution**:

1. Hard refresh: Ctrl+Shift+R
2. Clear browser cache
3. Try different browser
4. Restart Streamlit app

### Network Issues

#### Issue: "Connection timeout"

**Solution**:

1. Check internet connection
2. Verify OpenAI API is accessible
3. Check firewall settings
4. Try different network

#### Issue: "SSL certificate error"

**Solution**:

```bash
# Update certificates
pip install --upgrade certifi

# Or set environment variable
set CURL_CA_BUNDLE=""
```

## Debugging Tips

### Enable Debug Mode

```bash
# Run with debug logging
streamlit run app.py --logger.level=debug
```

### Check Console Output

Always check the terminal/console where you ran `streamlit run app.py` for error messages.

### Test Components Individually

```python
# Test email service
python -c "from backend.email_service import EmailService; es = EmailService(); print(len(es.load_inbox()))"

# Test prompt manager
python -c "from backend.prompt_manager import PromptManager; pm = PromptManager(); print(pm.load_prompts())"

# Test LLM service (requires API key)
python -c "from backend.llm_service import LLMService; llm = LLMService(); print('LLM service initialized')"
```

### Verify File Structure

```bash
# Check all files exist
dir /s /b

# Should show:
# app.py
# backend\agent.py
# backend\email_service.py
# backend\llm_service.py
# backend\prompt_manager.py
# backend\__init__.py
# data\mock_inbox.json
# data\prompts.json
# data\drafts.json
```

## Error Messages Explained

### "Error: OpenAI API error"

- Check API key is valid
- Verify internet connection
- Check OpenAI service status
- Verify account has credits

### "Error: Email not found"

- Email ID doesn't exist
- Inbox not loaded
- Try loading inbox again

### "Error: Failed to save prompts"

- File permission issue
- Disk full
- File is read-only

### "Error: JSON decode error"

- Corrupted JSON file
- Invalid JSON syntax
- Empty file

## Getting Help

If you still have issues:

1. **Check Documentation**:

   - README.md for setup
   - ARCHITECTURE.md for system details
   - QUICK_REFERENCE.md for common tasks

2. **Run Validation**:

   ```bash
   python test_setup.py
   ```

3. **Check Logs**:

   - Terminal output where app is running
   - Browser console (F12)

4. **Verify Setup**:

   - Python version: `python --version` (should be 3.8+)
   - Pip version: `pip --version`
   - Streamlit version: `streamlit --version`
   - OpenAI package: `pip show openai`

5. **Clean Reinstall**:

   ```bash
   # Remove virtual environment if exists
   rmdir /s /q venv

   # Create fresh environment
   python -m venv venv
   venv\Scripts\activate

   # Install dependencies
   pip install -r requirements.txt

   # Set API key
   set OPENAI_API_KEY=your_key

   # Run app
   streamlit run app.py
   ```

## Prevention Tips

1. **Always set API key before running**
2. **Run test_setup.py before demo**
3. **Keep backup of data files**
4. **Use virtual environment**
5. **Check internet connection**
6. **Verify Python version (3.8+)**
7. **Keep dependencies updated**

## Quick Fixes Checklist

- [ ] API key is set correctly
- [ ] All dependencies installed
- [ ] Data files exist and are valid JSON
- [ ] Running from project root directory
- [ ] Internet connection is working
- [ ] Port 8501 is available
- [ ] Python version is 3.8 or higher
- [ ] No firewall blocking the app
- [ ] Browser is up to date
- [ ] Sufficient disk space

## Still Not Working?

1. Delete everything and re-extract from submission
2. Follow README.md exactly
3. Run test_setup.py
4. Check all items in Quick Fixes Checklist
5. Review error messages carefully
6. Check OpenAI API status page

---

Most issues are resolved by:

1. Setting the API key correctly
2. Installing dependencies properly
3. Running from the correct directory
4. Having a stable internet connection
