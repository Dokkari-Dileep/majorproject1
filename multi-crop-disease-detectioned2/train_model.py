import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.model_selection import train_test_split
import json
import matplotlib.pyplot as plt
from PIL import Image

def create_dataset():
    """Load and prepare dataset"""
    data_dir = 'dataset'
    classes = [d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))]
    
    images = []
    labels = []
    class_names = []
    
    for idx, class_name in enumerate(classes):
        class_dir = os.path.join(data_dir, class_name)
        class_names.append(class_name)
        
        for img_file in os.listdir(class_dir):
            if img_file.endswith(('.jpg', '.jpeg', '.png')):
                try:
                    img_path = os.path.join(class_dir, img_file)
                    img = Image.open(img_path)
                    img = img.convert('RGB')
                    img = img.resize((224, 224))
                    img_array = np.array(img) / 255.0
                    
                    images.append(img_array)
                    labels.append(idx)
                except Exception as e:
                    print(f"Error loading {img_path}: {e}")
    
    images = np.array(images)
    labels = np.array(labels)
    
    return images, labels, class_names

def create_model(num_classes):
    """Create CNN model for disease classification"""
    model = models.Sequential([
        # Convolutional layers
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(256, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        
        # Fully connected layers
        layers.Flatten(),
        layers.Dropout(0.5),
        layers.Dense(512, activation='relu'),
        layers.Dropout(0.3),
        layers.Dense(256, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])
    
    return model

def train():
    """Train the model"""
    print("Loading dataset...")
    images, labels, class_names = create_dataset()
    
    if len(images) == 0:
        print("No images found in dataset!")
        return
    
    print(f"Dataset loaded: {len(images)} images, {len(class_names)} classes")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        images, labels, test_size=0.2, random_state=42, stratify=labels
    )
    
    # Data augmentation
    datagen = ImageDataGenerator(
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    # Create and compile model
    model = create_model(len(class_names))
    model.compile(
        optimizer=optimizers.Adam(learning_rate=0.001),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Train model
    print("Training model...")
    history = model.fit(
        datagen.flow(X_train, y_train, batch_size=32),
        validation_data=(X_test, y_test),
        epochs=30,
        verbose=1
    )
    
    # Save model
    os.makedirs('model', exist_ok=True)
    model.save('model/disease_model.h5')
    
    # Save class names
    with open('model/class_names.json', 'w') as f:
        json.dump(class_names, f)
    
    # Plot training history
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('model/training_history.png', dpi=300)
    plt.show()
    
    # Evaluate model
    test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"\nTest accuracy: {test_acc:.4f}")
    print(f"Test loss: {test_loss:.4f}")
    
    return model, class_names

if __name__ == '__main__':
    train()



import os
import numpy as np
import json
from PIL import Image

def create_dataset():
    """Load and prepare dataset - Lite version without TensorFlow"""
    print("Creating dataset...")
    
    data_dir = 'dataset'
    if not os.path.exists(data_dir):
        print(f"Dataset directory '{data_dir}' not found!")
        print("Creating sample dataset structure...")
        create_sample_dataset()
        return None, None, None
    
    classes = [d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))]
    
    if not classes:
        print("No classes found in dataset directory!")
        print("Please add disease folders with images to the 'dataset' directory.")
        return None, None, None
    
    print(f"Found {len(classes)} disease classes:")
    for cls in classes[:10]:  # Show first 10
        print(f"  - {cls}")
    if len(classes) > 10:
        print(f"  ... and {len(classes) - 10} more")
    
    # Count total images
    total_images = 0
    for cls in classes:
        class_dir = os.path.join(data_dir, cls)
        images = [f for f in os.listdir(class_dir) 
                 if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
        total_images += len(images)
    
    print(f"\nTotal images found: {total_images}")
    
    return classes

def create_sample_dataset():
    """Create a sample dataset structure"""
    sample_classes = [
        "Apple_Scab",
        "Apple_Healthy",
        "Tomato_Early_blight",
        "Tomato_Healthy",
        "Potato_Late_blight",
        "Potato_Healthy",
        "Grape_Black_rot",
        "Grape_Healthy",
        "Corn_Common_rust",
        "Corn_Healthy"
    ]
    
    for cls in sample_classes:
        class_dir = os.path.join('dataset', cls)
        os.makedirs(class_dir, exist_ok=True)
        
        # Create a readme file
        readme_content = f"""# {cls.replace('_', ' ')}

Place your {cls.replace('_', ' ')} images in this folder.

Requirements:
- Image format: JPG, PNG, JPEG
- Minimum size: 224x224 pixels
- Clear images of leaves
- At least 100 images per class for good results

You can find sample images from:
1. PlantVillage Dataset: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
2. PlantDoc: https://github.com/pratikkayal/PlantDoc-Dataset
3. Create your own by photographing crop leaves
"""
        
        with open(os.path.join(class_dir, 'README.txt'), 'w') as f:
            f.write(readme_content)
    
    print("Created sample dataset structure with README files")
    print("Please add your actual images to these folders")

def create_dummy_model():
    """Create a dummy model file for testing"""
    print("\nCreating dummy model for testing...")
    
    # Create class names
    class_names = [
        "Apple_Scab", "Apple_Black_Rot", "Apple_Cedar_apple_rust", "Apple_Healthy",
        "Tomato_Early_blight", "Tomato_Late_blight", "Tomato_Leaf_Mold", "Tomato_Healthy",
        "Potato_Early_blight", "Potato_Late_blight", "Potato_Healthy",
        "Grape_Black_rot", "Grape_Esca", "Grape_Leaf_blight", "Grape_Healthy",
        "Corn_Common_rust", "Corn_Northern_Leaf_Blight", "Corn_Healthy"
    ]
    
    # Save class names
    with open('model/class_names.json', 'w') as f:
        json.dump(class_names, f)
    
    print(f"✓ Created class_names.json with {len(class_names)} classes")
    
    # Create dummy model file (just a placeholder)
    with open('model/disease_model.h5', 'w') as f:
        f.write("DUMMY MODEL FILE - Please train with actual dataset\n")
        f.write("To train the actual model, install TensorFlow and run:\n")
        f.write("pip install tensorflow\n")
        f.write("python train_model_real.py\n")
    
    print("✓ Created dummy model file")
    print("\n⚠️  NOTE: This is a dummy model for testing the interface.")
    print("To train a real model, you need to:")
    print("1. Add your dataset images to the 'dataset' folder")
    print("2. Install TensorFlow: pip install tensorflow")
    print("3. Run the full training script")
    
    return class_names

def main():
    """Main training function"""
    print("="*60)
    print("  Multi-Crop Disease Detection - Model Setup")
    print("="*60)
    
    # Check dataset
    classes = create_dataset()
    
    if classes is None:
        print("\nNo dataset found. Creating dummy model for testing...")
        create_dummy_model()
    else:
        print("\n✓ Dataset structure verified")
        print("\nCreating model files...")
        create_dummy_model()
    
    print("\n" + "="*60)
    print("  Setup Complete!")
    print("="*60)
    print("\nNext steps:")
    print("1. Add your actual dataset images to the 'dataset' folder")
    print("2. For real training, install TensorFlow:")
    print("   pip install tensorflow==2.13.0")
    print("3. Run the training script again")
    print("\nFor now, the system will run in demo mode.")

if __name__ == '__main__':
    main()









