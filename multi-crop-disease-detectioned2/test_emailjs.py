"""
EmailJS Testing Script
Test EmailJS configuration and sending emails
"""

import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()

def test_emailjs():
    """Test EmailJS integration"""
    
    # EmailJS configuration
    service_id = os.getenv('EMAILJS_SERVICE_ID', '')
    template_id = os.getenv('EMAILJS_TEMPLATE_ID', '')
    user_id = os.getenv('EMAILJS_PUBLIC_KEY', '')
    
    if not all([service_id, template_id, user_id]):
        print("❌ EmailJS configuration missing. Check .env file.")
        print(f"Service ID: {'✓' if service_id else '✗'}")
        print(f"Template ID: {'✓' if template_id else '✗'}")
        print(f"User ID: {'✓' if user_id else '✗'}")
        return False
    
    # Test data
    test_data = {
        'service_id': service_id,
        'template_id': template_id,
        'user_id': user_id,
        'template_params': {
            'from_name': 'Test User',
            'from_email': 'test@example.com',
            'phone': '1234567890',
            'message': 'This is a test message from EmailJS testing script.',
            'feedback_type': 'Test',
            'rating': '5',
            'to_email': os.getenv('ADMIN_EMAIL', 'admin@example.com')
        }
    }
    
    try:
        # EmailJS API endpoint
        url = 'https://api.emailjs.com/api/v1.0/email/send'
        
        # Headers
        headers = {
            'Content-Type': 'application/json',
            'origin': 'http://localhost',
            'User-Agent': 'Mozilla/5.0'
        }
        
        print("🚀 Testing EmailJS integration...")
        print(f"📧 Sending test email to: {test_data['template_params']['to_email']}")
        
        # Send request
        response = requests.post(url, headers=headers, json=test_data)
        
        if response.status_code == 200:
            print("✅ EmailJS test successful!")
            print(f"📤 Response: {response.text}")
            return True
        else:
            print(f"❌ EmailJS test failed with status: {response.status_code}")
            print(f"📤 Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing EmailJS: {e}")
        return False

def check_feedback_log():
    """Check feedback log file"""
    try:
        if os.path.exists('feedback_log.json'):
            with open('feedback_log.json', 'r') as f:
                feedback = json.load(f)
                print(f"📊 Feedback log entries: {len(feedback)}")
                return True
        else:
            print("📄 Creating new feedback log file...")
            with open('feedback_log.json', 'w') as f:
                json.dump([], f)
            return True
    except Exception as e:
        print(f"❌ Error with feedback log: {e}")
        return False

def test_backup_email():
    """Test backup email functionality"""
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    
    # Configuration for backup email (using Gmail SMTP)
    smtp_server = 'smtp.gmail.com'
    smtp_port = 587
    sender_email = os.getenv('BACKUP_EMAIL', '')
    sender_password = os.getenv('BACKUP_EMAIL_PASSWORD', '')
    receiver_email = os.getenv('ADMIN_EMAIL', '')
    
    if not all([sender_email, sender_password, receiver_email]):
        print("⚠️ Backup email configuration incomplete")
        return False
    
    try:
        print("🔄 Testing backup email (SMTP)...")
        
        # Create message
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = receiver_email
        message['Subject'] = 'Test Email from Disease Detection System'
        
        body = """
        This is a test email from the Multi-Crop Disease Detection System.
        
        If you're receiving this, the backup email system is working correctly.
        
        System Details:
        - Application: CropGuard AI
        - Feature: Feedback/Notification System
        - Status: Operational
        
        Best regards,
        CropGuard AI Team
        """
        
        message.attach(MIMEText(body, 'plain'))
        
        # Connect and send
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(message)
        server.quit()
        
        print("✅ Backup email test successful!")
        return True
        
    except Exception as e:
        print(f"❌ Backup email test failed: {e}")
        return False

def main():
    """Main testing function"""
    print("=" * 50)
    print("🔧 EMAILJS & FEEDBACK SYSTEM TEST")
    print("=" * 50)
    
    # Test 1: Check configuration
    print("\n📋 Test 1: Configuration Check")
    load_dotenv()
    
    required_vars = [
        'EMAILJS_SERVICE_ID',
        'EMAILJS_TEMPLATE_ID', 
        'EMAILJS_PUBLIC_KEY',
        'ADMIN_EMAIL'
    ]
    
    all_present = True
    for var in required_vars:
        value = os.getenv(var)
        status = '✓' if value else '✗'
        print(f"  {status} {var}: {value if value else 'Not Set'}")
        if not value:
            all_present = False
    
    if not all_present:
        print("\n⚠️ Please set all required environment variables in .env file")
        print("   Required variables:")
        print("   - EMAILJS_SERVICE_ID")
        print("   - EMAILJS_TEMPLATE_ID")
        print("   - EMAILJS_PUBLIC_KEY")
        print("   - ADMIN_EMAIL")
        print("\n   Optional (for backup):")
        print("   - BACKUP_EMAIL")
        print("   - BACKUP_EMAIL_PASSWORD")
    
    # Test 2: Check feedback log
    print("\n📋 Test 2: Feedback Log System")
    feedback_log_ok = check_feedback_log()
    
    # Test 3: Test EmailJS
    print("\n📋 Test 3: EmailJS Integration")
    if all_present:
        emailjs_ok = test_emailjs()
    else:
        print("⏭️ Skipping - Configuration incomplete")
        emailjs_ok = False
    
    # Test 4: Backup email
    print("\n📋 Test 4: Backup Email System")
    backup_email = os.getenv('BACKUP_EMAIL')
    backup_password = os.getenv('BACKUP_EMAIL_PASSWORD')
    
    if backup_email and backup_password:
        backup_ok = test_backup_email()
    else:
        print("⏭️ Skipping - Backup email not configured")
        backup_ok = False
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 50)
    
    results = {
        "Configuration": "✓" if all_present else "✗",
        "Feedback Log": "✓" if feedback_log_ok else "✗",
        "EmailJS": "✓" if emailjs_ok else "✗",
        "Backup Email": "✓" if backup_ok else "N/A"
    }
    
    for test, result in results.items():
        print(f"  {test}: {result}")
    
    print("\n💡 Recommendations:")
    if not all_present:
        print("  • Complete .env file with EmailJS credentials")
    if not emailjs_ok and all_present:
        print("  • Check EmailJS service/template IDs")
        print("  • Verify EmailJS account is active")
    if backup_email and not backup_password:
        print("  • Add backup email password to .env")
    
    print("\n✅ Setup complete. Run 'python app.py' to start the application.")

if __name__ == '__main__':
    main()