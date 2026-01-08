import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Model settings
    MODEL_PATH = 'disease_model.h5'
    CLASS_NAMES_PATH = 'class_names.pkl'
    DISEASE_INFO_PATH = 'disease_info.json'
    
    # Image preprocessing
    IMG_SIZE = (224, 224)
    
    # Email configuration
    EMAILJS_USER_ID = os.getenv('EMAILJS_USER_ID', 'your_emailjs_user_id')
    EMAILJS_SERVICE_ID = os.getenv('EMAILJS_SERVICE_ID', 'your_service_id')
    EMAILJS_TEMPLATE_ID = os.getenv('EMAILJS_TEMPLATE_ID', 'your_template_id')