import cv2
import numpy as np
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define allowed classes (fruits, vegetables, and leafy greens)
ALLOWED_CLASSES = {
    'apple', 'banana', 'orange', 'pineapple', 'mango', 'strawberry',
    'broccoli', 'carrot', 'potato', 'tomato', 'cucumber', 'onion',
    'cabbages', 'spinach', 'lettuce', 'beans', 'brinjal', 'capsicum',
    'cauliflower', 'pumpkin', 'beetroot', 'coriander', 'mint', 'leafy vegetables'
}

# COCO class names for YOLO detection
COCO_CLASSES = [
    'person', 'bicycle', 'car', 'motorcycle', 'airplane', 'bus', 'train', 'truck', 'boat', 'traffic light',
    'fire hydrant', 'stop sign', 'parking meter', 'bench', 'bird', 'cat', 'dog', 'horse', 'sheep', 'cow',
    'elephant', 'bear', 'zebra', 'giraffe', 'backpack', 'umbrella', 'handbag', 'tie', 'suitcase', 'frisbee',
    'skis', 'snowboard', 'sports ball', 'kite', 'baseball bat', 'baseball glove', 'skateboard', 'surfboard',
    'tennis racket', 'bottle', 'wine glass', 'cup', 'fork', 'knife', 'spoon', 'bowl', 'banana', 'apple',
    'sandwich', 'orange', 'broccoli', 'carrot', 'hot dog', 'pizza', 'donut', 'cake', 'chair', 'couch',
    'potted plant', 'bed', 'dining table', 'toilet', 'tv', 'laptop', 'mouse', 'remote', 'keyboard',
    'cell phone', 'microwave', 'oven', 'toaster', 'sink', 'refrigerator', 'book', 'clock', 'vase',
    'scissors', 'teddy bear', 'hair drier', 'toothbrush'
]

# Define indices for food items in COCO dataset
FOOD_CLASS_INDICES = {
    46: 'banana',      # banana
    47: 'apple',       # apple
    48: 'sandwich',    # sandwich (not in our list, will be filtered)
    49: 'orange',      # orange
    50: 'broccoli',    # broccoli
    51: 'carrot',      # carrot
    52: 'hot dog',     # hot dog (not in our list, will be filtered)
    53: 'pizza',       # pizza (not in our list, will be filtered)
    54: 'donut',       # donut (not in our list, will be filtered)
    55: 'cake'         # cake (not in our list, will be filtered)
}

# Non-food classes that should trigger error message
NON_FOOD_CLASSES = set(range(0, 46)) | set(range(56, 80))

def is_allowed_class(class_name):
    """Check if a detected class is in our allowed list"""
    if not class_name:
        return False
    class_name_lower = class_name.lower().strip()
    # Direct match
    if class_name_lower in ALLOWED_CLASSES:
        return True
    # Partial match for more flexible detection
    for allowed_class in ALLOWED_CLASSES:
        if allowed_class in class_name_lower or class_name_lower in allowed_class:
            return True
    return False

def load_yolo_model():
    """Load YOLO model with proper error handling"""
    try:
        # Try to import YOLO
        from ultralytics import YOLO
        
        # Try to handle PyTorch safe globals
        try:
            from torch.serialization import add_safe_globals
            safe_list = []
            try:
                from ultralytics.nn.tasks import DetectionModel
                safe_list.append(DetectionModel)
            except Exception:
                pass
            try:
                from torch.nn.modules.container import Sequential
                safe_list.append(Sequential)
            except Exception:
                pass
            if safe_list:
                add_safe_globals(safe_list)
        except Exception:
            pass
            
        # Load model
        model = YOLO('yolov8n.pt')
        logger.info("YOLO model loaded successfully")
        return model
    except Exception as e:
        logger.error(f"Failed to load YOLO model: {e}")
        return None

def detect_objects(frame, model, confidence_threshold=0.5):
    """
    Detect objects in frame using YOLO
    
    Returns:
        allowed_detections: list of detections that are in our allowed list
        non_food_detected: boolean indicating if non-food objects were detected
    """
    if model is None:
        return [], False
    
    try:
        # Run detection
        results = model(frame, verbose=False)
        
        allowed_detections = []
        non_food_detected = False
        
        # Process results
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    
                    # Skip low confidence detections
                    if confidence < confidence_threshold:
                        continue
                    
                    # Check if it's a non-food object
                    if class_id in NON_FOOD_CLASSES:
                        non_food_detected = True
                        continue
                    
                    # Get class name
                    if class_id < len(COCO_CLASSES):
                        class_name = COCO_CLASSES[class_id]
                        
                        # Check if this is an allowed class
                        if is_allowed_class(class_name):
                            # Get bounding box coordinates
                            x1, y1, x2, y2 = map(int, box.xyxy[0])
                            allowed_detections.append({
                                'class_name': class_name,
                                'confidence': confidence,
                                'box': [x1, y1, x2-x1, y2-y1]  # x, y, width, height
                            })
        
        return allowed_detections, non_food_detected
        
    except Exception as e:
        logger.error(f"Error in object detection: {e}")
        return [], False

def draw_detections(frame, detections):
    """Draw detection boxes and labels on frame"""
    for detection in detections:
        class_name = detection['class_name']
        confidence = detection['confidence']
        x, y, w, h = detection['box']
        
        # Draw bounding box
        color = (0, 255, 0)  # Green for allowed classes
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        
        # Draw label
        label = f"{class_name}: {confidence:.2f}"
        cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

def draw_error_message(frame, message="Error: Non-food object detected. Only fruits and vegetables allowed."):
    """Display error message on frame"""
    # Create a semi-transparent overlay
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (frame.shape[1], 80), (0, 0, 255), -1)
    cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
    
    # Add error text
    cv2.putText(frame, message, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(frame, "Press 'q' to quit", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

def main():
    """Main function to run real-time webcam detection"""
    print("Initializing webcam...")
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    # Check if webcam opened successfully
    if not cap.isOpened():
        print("Cannot access webcam")
        return
    
    # Set camera properties for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    # Load YOLO model
    model = load_yolo_model()
    if model is None:
        print("Failed to load detection model. Exiting.")
        cap.release()
        return
    
    print("Webcam detection started. Press 'q' to quit.")
    print("Allowed classes:", ", ".join(sorted(ALLOWED_CLASSES)))
    
    frame_count = 0
    process_every_n_frames = 2  # Process every 2nd frame for better performance
    
    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        
        # Check if frame was read successfully
        if not ret:
            print("Failed to read frame from webcam")
            break
        
        frame_count += 1
        
        # Process frame for object detection
        if frame_count % process_every_n_frames == 0:
            # Detect objects in frame
            detections, non_food_detected = detect_objects(frame, model, confidence_threshold=0.4)
            
            # Create display frame
            display_frame = frame.copy()
            
            # If we detected non-food objects and no allowed detections, show error
            if non_food_detected and len(detections) == 0:
                draw_error_message(display_frame)
            # If we have allowed detections, draw them
            elif detections:
                draw_detections(display_frame, detections)
            
            # Display the frame
            cv2.imshow('Fruit & Vegetable Detection', display_frame)
        else:
            # Just display the frame without processing
            cv2.imshow('Fruit & Vegetable Detection', frame)
        
        # Break loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()
    print("Webcam detection stopped.")

if __name__ == "__main__":
    main()