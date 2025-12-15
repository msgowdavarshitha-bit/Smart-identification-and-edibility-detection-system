#!/usr/bin/env python3
"""
Debug script for fruit and vegetable detection issues
"""

import os
import sys
import numpy as np
from model import SmartDetectionModel
from utils import ImageProcessor

def debug_detection(image_path):
    """Debug the detection process step by step"""
    print(f"Debugging detection for image: {image_path}")
    
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"Error: Image file not found: {image_path}")
        return
    
    # Initialize model
    print("Initializing model...")
    model = SmartDetectionModel()
    
    # Check if model loaded
    if model.model is None:
        print("Error: Model not loaded")
        return
    
    print("Model loaded successfully")
    print(f"Number of classes: {len(model.class_names)}")
    
    # Copy image to temp location for processing
    import shutil
    import tempfile
    temp_dir = tempfile.mkdtemp()
    temp_image_path = os.path.join(temp_dir, "test_image.jpg")
    shutil.copy2(image_path, temp_image_path)
    
    try:
        # Process image
        print("Processing image...")
        ImageProcessor.resize_image(temp_image_path, 800)
        ImageProcessor.enhance_image(temp_image_path)
        
        # Run detection
        print("Running detection...")
        detections = model.detect_objects(temp_image_path)
        
        print(f"Detections found: {len(detections)}")
        for i, detection in enumerate(detections):
            print(f"Detection {i+1}:")
            print(f"  Class: {detection.get('class_name', 'Unknown')}")
            print(f"  Confidence: {detection.get('confidence', 0):.4f}")
            print(f"  Raw class: {detection.get('raw_class', 'Unknown')}")
        
        # If no detections, check why
        if len(detections) == 0:
            print("\nChecking why no detections were found...")
            
            # Run model prediction directly
            try:
                from keras.utils import load_img, img_to_array
                img = load_img(temp_image_path, target_size=(128, 128))
                x = img_to_array(img)
                x = np.expand_dims(x, axis=0)
                x = x / 255.0
                
                predictions = model.model.predict(x, verbose=0)
                probs = predictions[0]
                
                # Get top 5 predictions
                top_indices = np.argsort(probs)[::-1][:5]
                print("\nTop 5 predictions:")
                for i, idx in enumerate(top_indices):
                    class_name = model.class_names[idx] if idx < len(model.class_names) else f"Unknown_{idx}"
                    prob = probs[idx]
                    print(f"  {i+1}. {class_name}: {prob:.4f}")
                    
                    # Check if it's a fruit/vegetable
                    generic_name = model.map_to_generic_name(class_name)
                    is_fruit_veg = model.is_fruit_or_vegetable(generic_name)
                    print(f"     Generic name: {generic_name}, Is fruit/vegetable: {is_fruit_veg}")
                    
            except Exception as e:
                print(f"Error in direct prediction: {e}")
                
    finally:
        # Clean up
        try:
            shutil.rmtree(temp_dir)
        except:
            pass

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python debug_detection.py <image_path>")
        sys.exit(1)
        
    image_path = sys.argv[1]
    debug_detection(image_path)