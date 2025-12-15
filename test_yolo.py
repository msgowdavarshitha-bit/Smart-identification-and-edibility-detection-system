import os
import torch
from ultralytics import YOLO

# Add safe globals to handle PyTorch 2.6+ security features
try:
    from torch.serialization import add_safe_globals
    from ultralytics.nn.tasks import DetectionModel
    from torch.nn.modules.container import Sequential
    add_safe_globals([DetectionModel, Sequential])
    print("Added DetectionModel and Sequential to safe globals")
except Exception as e:
    print(f"Could not add safe globals: {e}")

# Test if we can load the best.pt model
try:
    print("Attempting to load best.pt model...")
    # Try with weights_only=False for PyTorch 2.6+
    model = YOLO('best.pt')
    print("Model loaded successfully!")
    print("Model names:", model.names if hasattr(model, 'names') else "Names not available")
    
    # Try to get model info
    if hasattr(model, 'info'):
        model.info()
    
except Exception as e:
    print(f"Error loading best.pt model: {e}")
    
    # Try to load yolov8n.pt as fallback
    try:
        print("Attempting to load yolov8n.pt model as fallback...")
        model = YOLO('yolov8n.pt')
        print("Fallback model loaded successfully!")
    except Exception as e2:
        print(f"Error loading fallback model: {e2}")