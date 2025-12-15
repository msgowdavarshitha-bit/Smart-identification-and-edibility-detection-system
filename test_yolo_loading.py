import torch
import os

# Add safe globals before importing ultralytics
try:
    from torch.serialization import add_safe_globals
    from ultralytics.nn.tasks import DetectionModel
    from torch.nn.modules.container import Sequential
    add_safe_globals([DetectionModel, Sequential])
    print("Added DetectionModel and Sequential to safe globals")
except Exception as e:
    print(f"Could not add safe globals before import: {e}")

from ultralytics import YOLO

# Test if we can load the best.pt model
try:
    print("Attempting to load best.pt model...")
    model = YOLO('best.pt')
    print("Model loaded successfully!")
    print("Model names:", model.names if hasattr(model, 'names') else "Names not available")
    
except Exception as e:
    print(f"Error loading best.pt model: {e}")
    
    # Try to load yolov8n.pt as fallback
    try:
        print("Attempting to load yolov8n.pt model as fallback...")
        model = YOLO('yolov8n.pt')
        print("Fallback model loaded successfully!")
    except Exception as e2:
        print(f"Error loading fallback model: {e2}")

# Test with explicit weights_only=False
try:
    print("\nTrying explicit weights_only=False approach...")
    # This is a workaround for PyTorch 2.6+ security features
    original_load = torch.load
    def patched_load(f, map_location=None, pickle_module=None, weights_only=False, **kwargs):
        return original_load(f, map_location, pickle_module, weights_only=False, **kwargs)
    
    torch.load = patched_load
    print("Patched torch.load to allow unsafe loading")
    
    # Now try to load the model
    print("Attempting to load best.pt model with patched torch.load...")
    model = YOLO('best.pt')
    print("Model loaded successfully with patch!")
    
    # Restore original torch.load
    torch.load = original_load
    print("Restored original torch.load")
    
except Exception as e:
    print(f"Error with patched loading: {e}")