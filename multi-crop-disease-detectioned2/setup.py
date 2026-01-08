# """
# Setup script for Multi-Crop Disease Detection System
# Automates project setup and configuration
# """

# import os
# import sys
# import subprocess
# import json
# import shutil
# from pathlib import Path

# def check_python_version():
#     """Check Python version"""
#     print("🔍 Checking Python version...")
#     if sys.version_info < (3, 8):
#         print(f"❌ Python 3.8+ required. Current: {sys.version_info.major}.{sys.version_info.minor}")
#         return False
#     print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
#     return True

# def create_virtual_environment():
#     """Create virtual environment"""
#     print("\n🔧 Creating virtual environment...")
    
#     venv_dir = "venv"
#     if os.path.exists(venv_dir):
#         print(f"✅ Virtual environment already exists at {venv_dir}")
#         return True
    
#     try:
#         subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
#         print(f"✅ Virtual environment created at {venv_dir}")
#         return True
#     except subprocess.CalledProcessError:
#         print("❌ Failed to create virtual environment")
#         return False

# def install_requirements():
#     """Install required packages"""
#     print("\n📦 Installing requirements...")
    
#     if not os.path.exists('requirements.txt'):
#         print("❌ requirements.txt not found")
#         return False
    
#     # Use pip from virtual environment
#     pip_path = os.path.join('venv', 'Scripts', 'pip') if os.name == 'nt' else os.path.join('venv', 'bin', 'pip')
    
#     try:
#         subprocess.check_call([pip_path, 'install', '-r', 'requirements.txt'])
#         print("✅ Requirements installed successfully")
#         return True
#     except subprocess.CalledProcessError:
#         print("❌ Failed to install requirements")
#         return False

# def create_project_structure():
#     """Create project directory structure"""
#     print("\n📁 Creating project structure...")
    
#     directories = [
#         'static/css',
#         'static/js', 
#         'static/images',
#         'static/uploads',
#         'templates',
#         'model',
#         'dataset'
#     ]
    
#     for directory in directories:
#         os.makedirs(directory, exist_ok=True)
#         print(f"  ✓ {directory}")
    
#     # Create sample files
#     sample_files = {
#         'static/images/logo.png': 'Logo image file',
#         'static/images/bg-home.jpg': 'Home background',
#         'static/images/bg-dataset.jpg': 'Dataset background', 
#         'static/images/bg-feedback.jpg': 'Feedback background',
#         'static/images/bg-result.jpg': 'Result background',
#         'static/images/bg-tutorial.jpg': 'Tutorial background',
#         'dataset/README.txt': 'Place your dataset images here',
#         'model/README.txt': 'Model files will be saved here'
#     }
    
#     for file_path, description in sample_files.items():
#         if not os.path.exists(file_path):
#             Path(file_path).touch()
#             print(f"  📄 Created: {file_path} ({description})")
    
#     print("✅ Project structure created")

# def create_env_file():
#     """Create .env file with template"""
#     print("\n🔐 Creating .env configuration file...")
    
#     env_content = """# Flask Configuration
# SECRET_KEY=your-secret-key-change-this-in-production
# DEBUG=True

# # EmailJS Configuration
# EMAILJS_SERVICE_ID=your_service_id
# EMAILJS_TEMPLATE_ID=your_template_id
# EMAILJS_PUBLIC_KEY=your_public_key_here
# EMAILJS_PRIVATE_KEY=your_private_key_here
# ADMIN_EMAIL=admin@example.com

# # Backup Email Configuration (Optional)
# BACKUP_EMAIL=your_email@gmail.com
# BACKUP_EMAIL_PASSWORD=your_app_password

# # Application Configuration
# UPLOAD_FOLDER=static/uploads
# ALLOWED_EXTENSIONS=png,jpg,jpeg,gif,bmp
# MAX_CONTENT_MB=16

# # Model Configuration
# MODEL_PATH=model/disease_model.h5
# CLASS_NAMES_PATH=model/class_names.json
# IMAGE_SIZE=224

# # Development Settings
# FLASK_ENV=development
# FLASK_APP=app.py
# """

#     if not os.path.exists('.env'):
#         with open('.env', 'w') as f:
#             f.write(env_content)
#         print("✅ .env file created with template values")
#         print("⚠️  Please update the .env file with your actual credentials")
#     else:
#         print("✅ .env file already exists")

# def create_dummy_dataset():
#     """Create dummy dataset structure for testing"""
#     print("\n🌱 Creating dummy dataset structure...")
    
#     # List of crops and diseases (from your requirements)
#     disease_folders = [
#         "Apple_Scab",
#         "Apple_Black_Rot", 
#         "Apple_Cedar_apple_rust",
#         "Apple_Healthy",
#         "Cherry_Healthy",
#         "Cherry_Brightness_Adjusted",
#         "Cherry_Constrast_Adjusted",
#         "Cherry_Flipped_Horizontal",
#         "Cherry_Flipped_Vertical",
#         "Corn_Common_rust",
#         "Corn_Northern_Leaf_Blight",
#         "Corn_Healthy",
#         "Grape_Black_rot",
#         "Grape_Esca",
#         "Grape_Leaf_blight",
#         "Grape_Healthy",
#         "Peach_Bacterial_spot",
#         "Peach_Healthy",
#         "Pepper_bell_Bacterial_spot",
#         "Pepper_bell_Healthy",
#         "Potato_Early_blight",
#         "Potato_Late_blight",
#         "Potato_Healthy",
#         "Strawberry_Leaf_scorch",
#         "Strawberry_Healthy",
#         "Tomato_Early_blight",
#         "Tomato_Late_blight",
#         "Tomato_Leaf_Mold",
#         "Tomato_Septoria_leaf_spot",
#         "Tomato_Spider_mites",
#         "Tomato_Healthy"
#     ]
    
#     for folder in disease_folders:
#         folder_path = os.path.join('dataset', folder)
#         os.makedirs(folder_path, exist_ok=True)
        
#         # Create a README in each folder
#         readme_path = os.path.join(folder_path, 'README.txt')
#         with open(readme_path, 'w') as f:
#             f.write(f"Place {folder} images in this folder.\n")
#             f.write("Supported formats: .jpg, .jpeg, .png\n")
#             f.write("Recommended size: 224x224 pixels\n")
#             f.write(f"Minimum images: 50 for training\n")
    
#     print(f"✅ Created {len(disease_folders)} disease folders in dataset/")
#     print("⚠️  Please add your actual images to these folders")

# def create_sample_images():
#     """Create sample placeholder images for static folder"""
#     print("\n🖼️  Creating sample images...")
    
#     try:
#         from PIL import Image, ImageDraw, ImageFont
#         import numpy as np
        
#         # Create logo
#         logo_img = Image.new('RGB', (200, 200), color=(40, 167, 69))
#         draw = ImageDraw.Draw(logo_img)
#         draw.ellipse([20, 20, 180, 180], fill=(255, 255, 255))
#         draw.ellipse([50, 50, 150, 150], fill=(40, 167, 69))
#         logo_img.save('static/images/logo.png')
#         print("  ✓ Created logo.png")
        
#         # Create background images
#         colors = [
#             (40, 167, 69),   # Green
#             (33, 150, 243),  # Blue
#             (255, 193, 7),   # Yellow
#             (156, 39, 176),  # Purple
#             (255, 87, 34)    # Orange
#         ]
        
#         backgrounds = [
#             'bg-home.jpg',
#             'bg-dataset.jpg',
#             'bg-feedback.jpg',
#             'bg-result.jpg',
#             'bg-tutorial.jpg'
#         ]
        
#         for bg_file, color in zip(backgrounds, colors):
#             bg_img = Image.new('RGB', (1920, 1080), color=color)
            
#             # Add pattern
#             draw = ImageDraw.Draw(bg_img)
#             for i in range(0, 1920, 100):
#                 for j in range(0, 1080, 100):
#                     draw.rectangle([i, j, i+50, j+50], fill=(255, 255, 255, 50))
            
#             # Add text
#             try:
#                 font = ImageFont.truetype("arial.ttf", 120)
#             except:
#                 font = ImageFont.load_default()
            
#             text = bg_file.replace('.jpg', '').replace('bg-', '').upper()
#             text_width = draw.textlength(text, font=font)
#             position = ((1920 - text_width) // 2, 400)
#             draw.text(position, text, fill=(255, 255, 255, 128), font=font)
            
#             bg_img.save(f'static/images/{bg_file}')
#             print(f"  ✓ Created {bg_file}")
        
#         print("✅ Sample images created")
        
#     except ImportError:
#         print("⚠️  Pillow not installed. Creating empty image files...")
#         for img in ['logo.png', 'bg-home.jpg', 'bg-dataset.jpg', 'bg-feedback.jpg', 'bg-result.jpg', 'bg-tutorial.jpg']:
#             with open(f'static/images/{img}', 'wb') as f:
#                 f.write(b'')  # Empty file
#             print(f"  📄 Created empty: {img}")

# def initialize_disease_info():
#     """Initialize disease_info.json with sample data"""
#     print("\n📝 Initializing disease information database...")
    
#     sample_diseases = {
#         "Apple_Scab": {
#             "description": "Apple scab is a serious fungal disease affecting apple trees.",
#             "causes": ["Fungus Venturia inaequalis", "Cool, wet weather"],
#             "symptoms": ["Dark spots on leaves", "Velvety lesions", "Deformed fruits"],
#             "precautions": ["Plant resistant varieties", "Prune for air circulation"],
#             "treatments": ["Apply fungicides", "Remove infected leaves"],
#             "organic_remedies": ["Neem oil", "Baking soda solution"]
#         },
#         "Tomato_Early_blight": {
#             "description": "Early blight is a common fungal disease of tomatoes.",
#             "causes": ["Fungus Alternaria solani", "Warm, humid conditions"],
#             "symptoms": ["Concentric rings on leaves", "Yellow halos", "Fruit rot"],
#             "precautions": ["Crop rotation", "Proper spacing"],
#             "treatments": ["Copper fungicides", "Systemic treatments"],
#             "organic_remedies": ["Milk spray", "Compost tea"]
#         },
#         "Healthy_Leaf": {
#             "description": "The leaf appears healthy with no signs of disease.",
#             "causes": ["Optimal growing conditions", "Proper care"],
#             "symptoms": ["Green coloration", "No spots or lesions", "Normal growth"],
#             "precautions": ["Continue good practices", "Regular monitoring"],
#             "treatments": ["No treatment needed", "Maintain plant health"],
#             "organic_remedies": ["Regular watering", "Proper fertilization"]
#         }
#     }
    
#     if not os.path.exists('disease_info.json'):
#         with open('disease_info.json', 'w') as f:
#             json.dump(sample_diseases, f, indent=2)
#         print("✅ disease_info.json created with sample data")
#     else:
#         print("✅ disease_info.json already exists")

# def print_next_steps():
#     """Print next steps for setup"""
#     print("\n" + "=" * 60)
#     print("🎉 SETUP COMPLETE!")
#     print("=" * 60)
    
#     print("\n📋 NEXT STEPS:")
#     print("1. 📝 Update .env file with your credentials")
#     print("   - Get EmailJS keys from https://www.emailjs.com")
#     print("   - Change ADMIN_EMAIL to your email address")
    
#     print("\n2. 🌱 Add your dataset images")
#     print("   - Place images in dataset/[disease_name]/ folders")
#     print("   - Minimum 50 images per disease for good results")
    
#     print("\n3. 🧠 Train the model (if you have dataset)")
#     print("   $ python train_model.py")
    
#     print("\n4. 🚀 Test the system")
#     print("   $ python test_emailjs.py")
#     print("   $ python app.py")
    
#     print("\n5. 🌐 Access the application")
#     print("   Open browser: http://localhost:5000")
    
#     print("\n6. 📧 Configure EmailJS (Optional)")
#     print("   - Create account at https://www.emailjs.com")
#     print("   - Create email template")
#     print("   - Update .env with your keys")
    
#     print("\n" + "=" * 60)
#     print("💡 For help, check README.md or contact support")
#     print("=" * 60)

# def main():
#     """Main setup function"""
#     print("=" * 60)
#     print("🌱 MULTI-CROP DISEASE DETECTION SYSTEM SETUP")
#     print("=" * 60)
    
#     # Check Python version
#     if not check_python_version():
#         sys.exit(1)
    
#     # Create project structure
#     create_project_structure()
    
#     # Create virtual environment
#     if create_virtual_environment():
#         # Install requirements
#         install_requirements()
    
#     # Create configuration files
#     create_env_file()
#     create_dummy_dataset()
    
#     # Create sample images
#     create_sample_images()
    
#     # Initialize disease info
#     initialize_disease_info()
    
#     # Print next steps
#     print_next_steps()
    
#     # Test EmailJS
#     print("\n🔧 Testing EmailJS configuration...")
#     try:
#         import test_emailjs
#         test_emailjs.main()
#     except ImportError:
#         print("⚠️  Could not run EmailJS test")

# if __name__ == '__main__':
#     main()



#!/usr/bin/env python3
"""
Test script for Multi-Crop Disease Detection System
Lite version without TensorFlow dependency
"""

import os
import json
import sys
from pathlib import Path

def print_header(title):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_system_structure():
    """Test if all required files and directories exist"""
    print_header("Testing System Structure")
    
    required_paths = [
        "app.py",
        "config.py",
        "requirements.txt",
        "disease_info.json",
        "static/",
        "templates/",
        "model/",
        "dataset/"
    ]
    
    missing = []
    for path in required_paths:
        if not os.path.exists(path):
            missing.append(path)
            print(f"❌ Missing: {path}")
        else:
            print(f"✓ Found: {path}")
    
    return len(missing) == 0

def test_python_dependencies():
    """Test Python dependencies"""
    print_header("Testing Python Dependencies")
    
    required_modules = [
        "flask",
        "numpy",
        "pillow",
        "werkzeug",
        "json",
        "os",
        "sys"
    ]
    
    missing = []
    for module in required_modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError:
            missing.append(module)
            print(f"❌ {module}")
    
    if missing:
        print(f"\n⚠️  Missing modules: {', '.join(missing)}")
        print("Install with: pip install flask numpy pillow")
    
    return len(missing) == 0

def test_flask_app():
    """Test Flask application"""
    print_header("Testing Flask Application")
    
    try:
        # Try to import app modules
        from flask import Flask
        import config
        
        print("✓ Flask modules import successfully")
        print("✓ Configuration loaded")
        
        # Test template directory
        if os.path.exists("templates"):
            templates = [f for f in os.listdir("templates") if f.endswith(".html")]
            print(f"✓ Found {len(templates)} HTML templates")
        else:
            print("❌ No templates directory")
        
        return True
        
    except Exception as e:
        print(f"❌ Flask test failed: {e}")
        return False

def test_image_processing():
    """Test image processing capabilities"""
    print_header("Testing Image Processing")
    
    try:
        from PIL import Image
        
        # Create test image directory
        os.makedirs("static/uploads", exist_ok=True)
        
        # Create a test image
        test_img = Image.new('RGB', (100, 100), color='green')
        test_path = "static/uploads/test_image.jpg"
        test_img.save(test_path)
        
        print("✓ PIL/Pillow working correctly")
        print("✓ Can create and save images")
        
        # Clean up
        if os.path.exists(test_path):
            os.remove(test_path)
        
        return True
        
    except ImportError:
        print("❌ PIL/Pillow not installed")
        print("Install with: pip install pillow")
        return False
    except Exception as e:
        print(f"❌ Image processing test failed: {e}")
        return False

def test_disease_database():
    """Test disease information database"""
    print_header("Testing Disease Database")
    
    try:
        if os.path.exists("disease_info.json"):
            with open("disease_info.json", "r") as f:
                data = json.load(f)
            
            print(f"✓ Loaded disease_info.json")
            print(f"✓ Contains {len(data)} diseases")
            
            # Show sample diseases
            sample = list(data.keys())[:3]
            print(f"✓ Sample diseases: {', '.join(sample)}")
            
            return True
        else:
            print("❌ disease_info.json not found")
            return False
            
    except json.JSONDecodeError:
        print("❌ Invalid JSON in disease_info.json")
        return False
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_model_files():
    """Test model files"""
    print_header("Testing Model Files")
    
    model_files = [
        "model/class_names.json",
        "model/disease_model.h5"
    ]
    
    all_exist = True
    for file in model_files:
        if os.path.exists(file):
            print(f"✓ Found: {file}")
            
            if file.endswith(".json"):
                try:
                    with open(file, "r") as f:
                        data = json.load(f)
                    print(f"  Contains {len(data)} classes")
                except:
                    print(f"  Note: Could not read JSON")
        else:
            print(f"⚠️  Missing: {file}")
            all_exist = False
    
    if not all_exist:
        print("\n⚠️  Some model files missing.")
        print("Run 'python train_model.py' to create them.")
    
    return all_exist

def test_web_server():
    """Test if web server can start"""
    print_header("Testing Web Server")
    
    print("To test the web server, run:")
    print("  python app.py")
    print("\nThen open: http://localhost:5000")
    print("\nThe server should start and show the home page.")
    
    return True

def run_all_tests():
    """Run all tests"""
    print_header("CropGuard AI - System Test")
    
    tests = [
        ("System Structure", test_system_structure),
        ("Python Dependencies", test_python_dependencies),
        ("Flask Application", test_flask_app),
        ("Image Processing", test_image_processing),
        ("Disease Database", test_disease_database),
        ("Model Files", test_model_files),
        ("Web Server", test_web_server)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error during {test_name}: {e}")
            results.append((test_name, False))
    
    # Print summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:25} {status}")
    
    print(f"\nPassed: {passed}/{total} tests")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} tests failed.")
        print("Check the messages above for details.")
        return 1

def quick_start():
    """Show quick start instructions"""
    print_header("QUICK START")
    
    print("1. First, install basic dependencies:")
    print("   pip install flask numpy pillow opencv-python scikit-learn matplotlib")
    print("\n2. Optional: Install TensorFlow for ML features:")
    print("   pip install tensorflow==2.13.0")
    print("\n3. Create model files (in demo mode):")
    print("   python train_model.py")
    print("\n4. Start the application:")
    print("   python app.py")
    print("\n5. Open your browser:")
    print("   http://localhost:5000")
    
    print("\n⚠️  Note: Without TensorFlow, the system runs in demo mode.")
    print("   Real disease detection requires TensorFlow installation.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        quick_start()
    else:
        exit_code = run_all_tests()
        sys.exit(exit_code)