"""
Quick validation script to test setup
Run this before the demo to ensure everything works
"""
import os
import sys

def check_dependencies():
    """Check if required packages are installed"""
    print("Checking dependencies...")
    required = ['streamlit', 'openai', 'dotenv']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print(f"\nInstall missing packages: pip install {' '.join(missing)}")
        return False
    return True

def check_api_key():
    """Check if API key is set (Groq or OpenAI)"""
    print("\nChecking API key...")
    from dotenv import load_dotenv
    load_dotenv()
    
    provider = os.getenv('LLM_PROVIDER', 'groq').lower()
    
    if provider == 'groq':
        api_key = os.getenv('GROQ_API_KEY')
        if api_key and api_key != 'your_groq_api_key_here':
            print(f"✓ Groq API key found (FREE!)")
            return True
        else:
            print("✗ Groq API key not found")
            print("Get FREE key at: https://console.groq.com")
            print("Set it with: set GROQ_API_KEY=your_key")
            print("Or create .env file with: GROQ_API_KEY=your_key")
            return False
    else:
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key and api_key != 'your_api_key_here':
            print(f"✓ OpenAI API key found")
            return True
        else:
            print("✗ OpenAI API key not found")
            print("Set it with: set OPENAI_API_KEY=your_key")
            print("Or create .env file with: OPENAI_API_KEY=your_key")
            return False

def check_data_files():
    """Check if data files exist"""
    print("\nChecking data files...")
    files = [
        'data/mock_inbox.json',
        'data/prompts.json',
        'data/drafts.json'
    ]
    
    all_exist = True
    for file in files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_exist = False
    
    return all_exist

def test_backend():
    """Test backend services"""
    print("\nTesting backend services...")
    
    try:
        from backend.email_service import EmailService
        from backend.prompt_manager import PromptManager
        
        # Test email service
        email_service = EmailService()
        emails = email_service.load_inbox()
        print(f"✓ Email service - {len(emails)} emails loaded")
        
        # Test prompt manager
        prompt_manager = PromptManager()
        prompts = prompt_manager.load_prompts()
        print(f"✓ Prompt manager - {len(prompts)} prompts loaded")
        
        return True
    except Exception as e:
        print(f"✗ Backend error: {e}")
        return False

def main():
    print("=" * 50)
    print("Email Productivity Agent - Setup Validation")
    print("=" * 50)
    
    checks = [
        ("Dependencies", check_dependencies),
        ("API Key", check_api_key),
        ("Data Files", check_data_files),
        ("Backend", test_backend)
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"Error in {name}: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("\n✓ All checks passed! Ready to run:")
        print("  streamlit run app.py")
    else:
        print("\n✗ Some checks failed. Fix issues above before running.")
        sys.exit(1)

if __name__ == "__main__":
    main()
