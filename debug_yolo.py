import torch
from ultralytics import YOLO
import cv2
import numpy as np

# Add safe globals to handle PyTorch 2.6+ security features
try:
    from torch.serialization import add_safe_globals
    from ultralytics.nn.tasks import DetectionModel
    from torch.nn.modules.container import Sequential
    add_safe_globals([DetectionModel, Sequential])
    print("Added DetectionModel and Sequential to safe globals")
except Exception as e:
    print(f"Could not add safe globals: {e}")

# Patch torch.load for YOLO model loading
original_load = torch.load
def patched_load(f, map_location=None, pickle_module=None, weights_only=False, **kwargs):
    return original_load(f, map_location, pickle_module, weights_only=False, **kwargs)

torch.load = patched_load
print("Patched torch.load to allow unsafe loading")

try:
    # Load the best.pt model
    model = YOLO('best.pt')
    print("Model loaded successfully!")
    
    # Print model info
    print("Model names:", model.names if hasattr(model, 'names') else "Names not available")
    
    # Create a simple test image (white square on black background)
    test_img = np.ones((416, 416, 3), dtype=np.uint8) * 255
    cv2.rectangle(test_img, (100, 100), (300, 300), (0, 0, 0), -1)
    cv2.imwrite('test_image.jpg', test_img)
    
    # Run detection on test image
    results = model('test_image.jpg')
    
    print("Detection results:")
    for result in results:
        if hasattr(result, 'boxes') and result.boxes is not None:
            for box in result.boxes:
                # Get class info
                class_id = int(box.cls.item()) if hasattr(box.cls, 'item') else int(box.cls)
                confidence = float(box.conf.item()) if hasattr(box.conf, 'item') else float(box.conf)
                
                # Get class name from YOLO model
                if hasattr(model, 'names') and class_id < len(model.names):
                    class_name = model.names[class_id]
                    print(f"  Class: {class_name} (ID: {class_id}), Confidence: {confidence:.2f}")
                    
except Exception as e:
    print(f"Error: {e}")
finally:
    # Restore original torch.load
    torch.load = original_load
    print("Restored original torch.load")