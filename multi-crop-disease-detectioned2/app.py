# import os
# import json
# import pickle
# import numpy as np
# from PIL import Image
# from flask import Flask, render_template, request, jsonify, send_from_directory
# from flask_cors import CORS
# import tensorflow as tf
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image
# import cv2

# app = Flask(__name__)
# CORS(app)
# app.config.from_object('config.Config')

# # Create directories
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs('static/images', exist_ok=True)

# # Load model and class names
# model = None
# class_names = []
# disease_info = {}

# def load_resources():
#     """Load ML model and related resources"""
#     global model, class_names, disease_info
    
#     try:
#         # Load trained model
#         model = load_model(app.config['MODEL_PATH'])
#         print("✅ Model loaded successfully")
        
#         # Load class names
#         with open(app.config['CLASS_NAMES_PATH'], 'rb') as f:
#             class_names = pickle.load(f)
#         print(f"✅ Loaded {len(class_names)} class names")
        
#         # Load disease information
#         with open(app.config['DISEASE_INFO_PATH'], 'r') as f:
#             disease_info = json.load(f)
#         print("✅ Disease information loaded")
        
#     except Exception as e:
#         print(f"❌ Error loading resources: {e}")

# # Load resources on startup
# load_resources()

# def allowed_file(filename):
#     """Check if file extension is allowed"""
#     return '.' in filename and \
#            filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# def preprocess_image(img_path):
#     """Preprocess image for model prediction"""
#     try:
#         # Read and resize image
#         img = Image.open(img_path)
#         img = img.resize(app.config['IMG_SIZE'])
        
#         # Convert to array and normalize
#         img_array = np.array(img)
#         img_array = img_array / 255.0
        
#         # Add batch dimension
#         img_array = np.expand_dims(img_array, axis=0)
        
#         return img_array
#     except Exception as e:
#         print(f"Error preprocessing image: {e}")
#         return None

# def predict_disease(img_path):
#     """Predict disease from image"""
#     try:
#         # Preprocess image
#         img_array = preprocess_image(img_path)
#         if img_array is None:
#             return None
        
#         # Make prediction
#         predictions = model.predict(img_array)
#         predicted_class_idx = np.argmax(predictions[0])
#         confidence = float(predictions[0][predicted_class_idx])
        
#         # Get class name
#         predicted_class = class_names[predicted_class_idx]
        
#         # Get disease information
#         disease_data = disease_info.get(predicted_class, {
#             "name": predicted_class,
#             "symptoms": "Symptoms information not available",
#             "treatment": "Treatment information not available",
#             "prevention": "Prevention measures not available",
#             "chemical_control": "Consult local agricultural expert",
#             "organic_control": "Use neem oil or other organic pesticides"
#         })
        
#         return {
#             "disease": predicted_class,
#             "confidence": confidence,
#             "info": disease_data
#         }
        
#     except Exception as e:
#         print(f"Error predicting disease: {e}")
#         return None

# @app.route('/')
# def home():
#     """Home page"""
#     return render_template('index.html')

# @app.route('/dataset')
# def dataset_page():
#     """Dataset page"""
#     return render_template('dataset.html')

# @app.route('/feedback')
# def feedback_page():
#     """Feedback page"""
#     return render_template('feedback.html')

# @app.route('/tutorial')
# def tutorial_page():
#     """Tutorial page"""
#     return render_template('tutorial.html')

# @app.route('/predict', methods=['POST'])
# def predict():
#     """Handle disease prediction"""
#     try:
#         if 'file' not in request.files:
#             return jsonify({'error': 'No file uploaded'}), 400
        
#         file = request.files['file']
        
#         if file.filename == '':
#             return jsonify({'error': 'No file selected'}), 400
        
#         if file and allowed_file(file.filename):
#             # Save uploaded file
#             filename = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
#             file.save(filename)
            
#             # Predict disease
#             result = predict_disease(filename)
            
#             if result:
#                 return jsonify(result)
#             else:
#                 return jsonify({'error': 'Prediction failed'}), 500
        
#         return jsonify({'error': 'Invalid file type'}), 400
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/get_diseases')
# def get_diseases():
#     """Get list of all diseases in dataset"""
#     try:
#         diseases = list(disease_info.keys())
#         return jsonify({'diseases': diseases})
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/send_feedback', methods=['POST'])
# def send_feedback():
#     """Handle feedback submission"""
#     try:
#         data = request.json
#         name = data.get('name')
#         email = data.get('email')
#         contact = data.get('contact')
#         message = data.get('message')
        
#         # Here you would typically save to database or send email
#         print(f"Feedback received from {name} ({email}): {message}")
        
#         return jsonify({
#             'success': True,
#             'message': 'Thank you for your feedback! We will contact you soon.'
#         })
        
#     except Exception as e:
#         return jsonify({'error': str(e)}), 500

# @app.route('/uploads/<filename>')
# def uploaded_file(filename):
#     """Serve uploaded files"""
#     return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# if __name__ == '__main__':
#     app.run(debug=True, host='0.0.0.0', port=5000)



















import os
import json
import smtplib
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_from_directory
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

import smtplib
from email.message import EmailMessage

def send_feedback_email(name, email, contact, category, subject, message, rating):
    admin_email = "dokkaridileep02@gmail.com"

    msg = EmailMessage()
    msg["Subject"] = f"New Feedback: {subject}"
    msg["From"] = email
    msg["To"] = admin_email

    msg.set_content(f"""
Name: {name}
Email: {email}
Contact: {contact}
Category: {category}
Rating: {rating}

Message:
{message}
""")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("dokkaridileep02@gmail.com", "wtgnntcqksxsipdb")
        server.send_message(msg)


# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'aJPsrKrxlGlGEXb0jFSNY')

# Email Configuration - REMOVED SPACE from password!
GMAIL_USER = os.getenv('GMAIL_USER', 'dokkaridileep02@gmail.com')
GMAIL_APP_PASSWORD = os.getenv('GMAIL_APP_PASSWORD', 'wtgnntcqksxsipdb')  # NO SPACE at beginning!
ADMIN_EMAIL = os.getenv('ADMIN_EMAIL', 'dokkaridileep02@gmail.com')

# Ensure logs directory exists
if not os.path.exists('logs'):
    os.makedirs('logs')

def send_simple_email(form_data):
    """Send email using SMTP"""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = GMAIL_USER
        msg['To'] = ADMIN_EMAIL
        msg['Subject'] = f"New Feedback: {form_data.get('subject', 'No Subject')}"
        
        # Create email body
        body = f"""
        NEW FEEDBACK RECEIVED
        
        Name: {form_data.get('name', 'Not provided')}
        Email: {form_data.get('email', 'Not provided')}
        Phone: {form_data.get('contact', 'Not provided')}
        
        Feedback Type: {form_data.get('category', 'Not specified')}
        Rating: {form_data.get('rating', 'Not rated')}/5
        Subject: {form_data.get('subject', 'No subject')}
        
        Message:
        {form_data.get('message', 'No message')}
        
        Subscribe to updates: {'Yes' if form_data.get('subscribe') else 'No'}
        
        Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        return True, "Email sent successfully"
        
    except smtplib.SMTPAuthenticationError:
        return False, "SMTP Authentication failed. Check your App Password."
    except Exception as e:
        return False, f"Email error: {str(e)}"

def save_feedback(form_data):
    """Save feedback to JSON file"""
    try:
        log_file = 'logs/feedback.json'
        
        # Read existing data
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                try:
                    data = json.load(f)
                except:
                    data = []
        else:
            data = []
        
        # Add new feedback
        form_data['timestamp'] = datetime.now().isoformat()
        form_data['id'] = len(data) + 1
        data.append(form_data)
        
        # Save back
        with open(log_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        return True, f"Feedback saved (ID: {form_data['id']})"
    except Exception as e:
        return False, f"Save error: {str(e)}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        contact = request.form.get("contact")
        category = request.form.get("category")
        subject = request.form.get("subject")
        message = request.form.get("message")
        rating = request.form.get("rating")

        # Save feedback locally
        # Inside your /feedback POST route
        success, message = send_simple_email({
            "name": name,
            "email": email,
            "contact": contact,
            "category": category,
            "subject": subject,
            "message": message,
            "rating": rating,
            "subscribe": request.form.get("subscribe")
        })
        print(f"📧 Email sent? {success} - {message}")


        # Send email
        try:
            email_success, email_message = send_simple_email({
                "name": name,
                "email": email,
                "contact": contact,
                "category": category,
                "subject": subject,
                "message": message,
                "rating": rating,
                "subscribe": request.form.get("subscribe")
            })
        except Exception as e:
            email_success, email_message = False, str(e)

        # Provide feedback to user
        if email_success:
            return render_template("feedback.html", msg="✅ Feedback sent successfully!")
        else:
            return render_template("feedback.html", msg=f"⚠️ Feedback saved but email failed: {email_message}")

    return render_template("feedback.html")

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    try:
        # Get form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        print("📨 Received feedback:", data)
        
        # Validate required fields
        required = ['name', 'email', 'subject', 'message']
        missing = [field for field in required if not data.get(field)]
        
        if missing:
            return jsonify({
                'success': False,
                'message': f'Missing fields: {", ".join(missing)}'
            }), 400
        
        # Save feedback
        save_success, save_message = save_feedback(data)
        print(f"💾 Save result: {save_success} - {save_message}")
        
        # Try to send email
        if GMAIL_APP_PASSWORD:
            email_success, email_message = send_simple_email(data)
            print(f"📧 Email result: {email_success} - {email_message}")
            
            if email_success:
                return jsonify({
                    'success': True,
                    'message': 'Feedback submitted successfully! Email sent.',
                    'feedback_id': data.get('id')
                })
            else:
                # Email failed but data saved
                return jsonify({
                    'success': True,
                    'message': 'Feedback saved but email failed.',
                    'warning': email_message,
                    'feedback_id': data.get('id')
                })
        else:
            # No email password configured
            return jsonify({
                'success': True,
                'message': 'Feedback saved. Email not configured.',
                'feedback_id': data.get('id')
            })
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500

@app.route('/test-email')
def test_email():
    """Test email endpoint"""
    try:
        test_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Email',
            'message': 'This is a test email from the system.',
            'category': 'test',
            'rating': '5'
        }
        
        if not GMAIL_APP_PASSWORD:
            return jsonify({
                'success': False,
                'message': 'GMAIL_APP_PASSWORD not configured in .env file'
            })
        
        success, message = send_simple_email(test_data)
        
        return jsonify({
            'success': success,
            'message': message
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

@app.route('/check-feedback')
def check_feedback():
    """Check saved feedback"""
    try:
        log_file = 'logs/feedback.json'
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                data = json.load(f)
            return jsonify({
                'success': True,
                'count': len(data),
                'feedback': data
            })
        else:
            return jsonify({
                'success': True,
                'count': 0,
                'feedback': []
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

# Routes for dataset and tutorial - LOADING FROM TEMPLATES
@app.route('/dataset')
def dataset():
    """Render dataset page from templates"""
    try:
        return render_template('dataset.html')
    except Exception as e:
        return f"""
        <html>
        <head><title>Dataset Page</title></head>
        <body>
            <h1>Dataset Page</h1>
            <p>Error loading dataset.html: {str(e)}</p>
            <p>Make sure dataset.html exists in the templates folder.</p>
        </body>
        </html>
        """

@app.route('/tutorial')
def tutorial():
    """Render tutorial page from templates"""
    try:
        return render_template('tutorial.html')
    except Exception as e:
        return f"""
        <html>
        <head><title>Tutorial Page</title></head>
        <body>
            <h1>Tutorial Page</h1>
            <p>Error loading tutorial.html: {str(e)}</p>
            <p>Make sure tutorial.html exists in the templates folder.</p>
        </body>
        </html>
        """

@app.route('/favicon.ico')
def favicon():
    return send_from_directory('static', 'favicon.ico')

# Error handlers to avoid TemplateNotFound errors
@app.errorhandler(404)
def page_not_found(e):
    return """
    <html>
    <head><title>404 - Page Not Found</title></head>
    <body>
        <h1>404 - Page Not Found</h1>
        <p>The page you are looking for does not exist.</p>
        <p><a href="/">Go to Home Page</a></p>
    </body>
    </html>
    """, 404

@app.errorhandler(500)
def internal_server_error(e):
    return """
    <html>
    <head><title>500 - Internal Server Error</title></head>
    <body>
        <h1>500 - Internal Server Error</h1>
        <p>Something went wrong on our server.</p>
        <p><a href="/">Go to Home Page</a></p>
    </body>
    </html>
    """, 500

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Starting AgriDetect System")
    print("=" * 60)
    
    # Check email configuration
    if not GMAIL_APP_PASSWORD:
        print("⚠️ WARNING: GMAIL_APP_PASSWORD not set in .env file")
        print("   Emails will NOT be sent without this.")
        print("\n📋 Steps to configure:")
        print("   1. Enable 2-Step Verification on Google")
        print("   2. Generate an App Password")
        print("   3. Add to .env: GMAIL_APP_PASSWORD=your-16-char-password")
    else:
        print(f"✅ Email configured for: {GMAIL_USER}")
    
    # Test the password
    print("\n🔧 Testing email configuration...")
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        server.quit()
        print("✅ Email authentication successful!")
    except Exception as e:
        print(f"❌ Email authentication failed: {e}")
        print("   Make sure your App Password is correct and 2-Step Verification is enabled.")
    
    print(f"\n🌐 Server running on: http://localhost:5000")
    print(f"📧 Admin email: {ADMIN_EMAIL}")
    print("\n📋 Available routes:")
    print("   /               - Home page")
    print("   /feedback       - Feedback form")
    print("   /submit-feedback - Submit feedback")
    print("   /test-email     - Test email")
    print("   /check-feedback - View saved feedback")
    print("   /dataset        - Dataset page (from templates/dataset.html)")
    print("   /tutorial       - Tutorial page (from templates/tutorial.html)")
    print("\n🔧 Debug: Add ?test=1 to any URL for debug info")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)