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

def initialize_camera():
    """Initialize camera with different backends"""
    backends = [
        cv2.CAP_DSHOW,    # DirectShow (Windows)
        cv2.CAP_MSMF,     # Microsoft Media Foundation (Windows)
        cv2.CAP_ANY       # Any available backend
    ]
    
    for backend in backends:
        try:
            print(f"Trying backend: {backend}")
            cap = cv2.VideoCapture(0, backend)
            if cap.isOpened():
                # Try to read a frame
                ret, frame = cap.read()
                if ret:
                    print(f"Camera initialized successfully with backend: {backend}")
                    return cap
                else:
                    cap.release()
        except Exception as e:
            print(f"Failed with backend {backend}: {e}")
            continue
    
    # If all backends fail, try without specifying backend
    print("Trying default initialization...")
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            print("Camera initialized successfully with default settings")
            return cap
        else:
            cap.release()
    
    return None

def detect_color_properties(frame):
    """Detect color properties of objects in frame"""
    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Define color ranges for common fruits/vegetables
    color_ranges = {
        'red': ([0, 50, 50], [10, 255, 255]),      # Red (lower range)
        'red2': ([170, 50, 50], [180, 255, 255]),  # Red (upper range)
        'green': ([40, 50, 50], [80, 255, 255]),   # Green
        'yellow': ([20, 50, 50], [30, 255, 255]),  # Yellow
        'orange': ([10, 50, 50], [20, 255, 255]),  # Orange
        'purple': ([120, 50, 50], [150, 255, 255]), # Purple
        'blue': ([90, 50, 50], [120, 255, 255]),   # Blue
    }
    
    color_masks = {}
    for color_name, (lower, upper) in color_ranges.items():
        lower = np.array(lower, dtype=np.uint8)
        upper = np.array(upper, dtype=np.uint8)
        mask = cv2.inRange(hsv, lower, upper)
        color_masks[color_name] = mask
    
    return color_masks

def detect_shapes(contours):
    """Detect shapes from contours"""
    shapes = []
    for contour in contours:
        # Calculate area
        area = cv2.contourArea(contour)
        
        # Filter small areas
        if area < 500:
            continue
            
        # Calculate perimeter
        perimeter = cv2.arcLength(contour, True)
        
        # Approximate contour to polygon
        epsilon = 0.02 * perimeter
        approx = cv2.approxPolyDP(contour, epsilon, True)
        
        # Get bounding rectangle
        x, y, w, h = cv2.boundingRect(contour)
        
        # Classify shape based on number of vertices and aspect ratio
        if len(approx) == 3:
            shape_type = "triangle"
        elif len(approx) == 4:
            # Check if it's a square or rectangle
            aspect_ratio = float(w) / h
            if 0.95 <= aspect_ratio <= 1.05:
                shape_type = "square"
            else:
                shape_type = "rectangle"
        elif len(approx) > 4 and len(approx) < 8:
            # Check if it's a circle or ellipse
            circularity = 4 * np.pi * area / (perimeter * perimeter)
            if circularity > 0.7:
                shape_type = "circle"
            else:
                shape_type = "polygon"
        elif len(approx) >= 8:
            # Likely a circle or ellipse
            circularity = 4 * np.pi * area / (perimeter * perimeter)
            if circularity > 0.7:
                shape_type = "circle"
            else:
                shape_type = "complex"
        else:
            shape_type = "irregular"
            
        shapes.append({
            'contour': contour,
            'area': area,
            'perimeter': perimeter,
            'shape_type': shape_type,
            'bounding_box': (x, y, w, h)
        })
    
    return shapes

def classify_fruit_vegetable(shape_info, color_masks, frame):
    """Classify detected shape as a fruit or vegetable based on shape, color, and size"""
    x, y, w, h = shape_info['bounding_box']
    shape_type = shape_info['shape_type']
    area = shape_info['area']
    
    # Ensure we don't go out of bounds
    x = max(0, x)
    y = max(0, y)
    w = min(w, frame.shape[1] - x)
    h = min(h, frame.shape[0] - y)
    
    # Analyze dominant colors in the region
    color_scores = {}
    for color_name, mask in color_masks.items():
        # Extract region from mask
        if y+h <= mask.shape[0] and x+w <= mask.shape[1]:
            region_mask = mask[y:y+h, x:x+w]
            color_pixels = cv2.countNonZero(region_mask)
            total_pixels = w * h
            if total_pixels > 0:
                color_scores[color_name] = color_pixels / total_pixels
            else:
                color_scores[color_name] = 0
        else:
            color_scores[color_name] = 0
    
    # Find dominant color
    dominant_color = max(color_scores, key=color_scores.get) if color_scores and max(color_scores.values()) > 0 else 'unknown'
    color_score = color_scores.get(dominant_color, 0)
    
    # Simple classification based on shape, color, and size
    classification = "unknown"
    confidence = 0.0
    
    # Round fruits (apples, oranges, tomatoes)
    if shape_type == "circle" and area > 1000:
        if dominant_color in ['red', 'red2'] and color_score > 0.3:
            classification = "apple"
            confidence = min(0.9, color_score + 0.1)
        elif dominant_color == 'orange' and color_score > 0.3:
            classification = "orange"
            confidence = min(0.9, color_score + 0.1)
        elif dominant_color in ['red', 'red2'] and color_score > 0.2:
            classification = "tomato"
            confidence = min(0.8, color_score + 0.1)
    
    # Elongated fruits/vegetables (bananas, cucumbers)
    elif shape_type in ["rectangle"] and (w > 2 * h or h > 2 * w) and area > 1000:
        if dominant_color in ['yellow', 'orange'] and color_score > 0.3:
            if w > h:  # Horizontal
                classification = "banana"
            else:  # Vertical
                classification = "cucumber"
            confidence = min(0.8, color_score)
    
    # Round vegetables (potatoes, onions)
    elif shape_type == "circle" and area > 1500:
        if dominant_color in ['brown', 'yellow'] and color_score > 0.2:
            classification = "potato" if dominant_color == 'brown' else "onion"
            confidence = min(0.7, color_score + 0.1)
    
    # Leafy vegetables (spinach, lettuce, leafy vegetables)
    elif shape_type in ["complex", "irregular"] and area > 1500:
        if dominant_color == 'green' and color_score > 0.4:
            classification = "leafy vegetables"
            confidence = min(0.7, color_score)
        elif dominant_color == 'green' and color_score > 0.2:
            classification = "spinach"
            confidence = min(0.6, color_score)
    
    # Other vegetables based on color
    elif dominant_color == 'green' and color_score > 0.3 and area > 1000:
        classification = "broccoli"
        confidence = min(0.6, color_score)
    elif dominant_color == 'purple' and color_score > 0.3 and area > 1000:
        classification = "brinjal"
        confidence = min(0.6, color_score)
    elif dominant_color in ['red', 'red2'] and color_score > 0.3 and area > 1000:
        classification = "capsicum"
        confidence = min(0.6, color_score)
    
    return classification, confidence

def detect_objects(frame):
    """Detect fruits and vegetables in frame using classical computer vision"""
    try:
        # Create a copy for processing
        processed_frame = frame.copy()
        
        # Detect color properties
        color_masks = detect_color_properties(frame)
        
        # Combine all color masks
        combined_mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        for mask in color_masks.values():
            combined_mask = cv2.bitwise_or(combined_mask, mask)
        
        # Apply morphological operations to clean up the mask
        kernel = np.ones((5, 5), np.uint8)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Detect shapes
        shapes = detect_shapes(contours)
        
        # Classify each shape
        detections = []
        for shape in shapes:
            class_name, confidence = classify_fruit_vegetable(shape, color_masks, frame)
            if class_name != "unknown" and confidence > 0.3:
                detections.append({
                    'class_name': class_name,
                    'confidence': confidence,
                    'box': shape['bounding_box']
                })
        
        # Since we're using classical CV, we assume no non-food objects are detected
        # In a real implementation with more sophisticated detection, we might identify non-food objects
        return detections, False
    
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
    
    # Initialize webcam with different backends
    cap = initialize_camera()
    
    # Check if webcam opened successfully
    if cap is None:
        print("Cannot access webcam")
        return
    
    # Set camera properties for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    print("Webcam detection started. Press 'q' to quit.")
    print("Allowed classes:", ", ".join(sorted(ALLOWED_CLASSES)))
    
    frame_count = 0
    process_every_n_frames = 3  # Process every 3rd frame for better performance
    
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
            detections, non_food_detected = detect_objects(frame)
            
            # Filter detections to only allowed classes (double-check)
            allowed_detections = []
            for detection in detections:
                if is_allowed_class(detection['class_name']):
                    allowed_detections.append(detection)
            
            # Create display frame
            display_frame = frame.copy()
            
            # If we detected non-food objects and no allowed detections, show error
            # In this simple version, we don't detect non-food objects, so we skip this
            # If we have allowed detections, draw them
            if allowed_detections:
                draw_detections(display_frame, allowed_detections)
            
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