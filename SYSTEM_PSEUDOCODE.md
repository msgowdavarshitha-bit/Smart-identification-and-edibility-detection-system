# Fruit and Vegetable Detection System - Code Snippets and Pseudocode

## 1. Webcam Detection Logic

### Description
Real-time fruit/vegetable detection using webcam feed with optimized frame processing and confidence filtering.

### Pseudocode
```
INPUT: Live video stream
OUTPUT: Annotated video frames with bounding boxes

INITIALIZE camera at 15 FPS
SET confidence_threshold = 0.5
SET min_bbox_area = 100

WHILE detection_active:
    READ frame
    IF frame_count % 3 == 0:  // Process every 3rd frame
        RESIZE frame to 640×480 if larger
        RUN detection_model on frame
        FOR each detection:
            IF confidence >= threshold AND bbox_area >= min_area:
                DRAW bounding_box on frame
                LABEL with class_name and confidence
        STREAM annotated frame to client
```

## 2. Image Upload Processing

### Description
Handles uploaded images through validation, preprocessing, and detection pipeline.

### Pseudocode
```
INPUT: Image file (JPG/PNG ≤ 5MB)
OUTPUT: Detection results JSON

FUNCTION process_upload(file):
    IF file.size > 5MB:
        RETURN error "File too large"
    IF file.extension NOT in [jpg, png]:
        RETURN error "Invalid format"
    
    SANITIZE filename
    SAVE file to uploads/
    PREPROCESS image (resize, enhance)
    detections = RUN detection_model on image
    
    IF detections.empty OR max_confidence < 0.5:
        RETURN {"success": false, "message": "No fruit/vegetable detected"}
    
    RETURN {"success": true, "detections": detections}
```

## 3. Database Storage

### Description
Stores detection history with timestamps and metadata for analytics and retrieval.

### Pseudocode
```
DATA MODEL DetectionRecord:
    id: string
    timestamp: datetime
    image_path: string
    detections: array[Detections]
    health_data: object

FUNCTION save_detection(record):
    VALIDATE record fields
    INSERT record into SQLite table
    RETURN success_status

FUNCTION get_history(filters):
    QUERY detections ORDER BY timestamp DESC
    APPLY class_name filter if provided
    LIMIT results to 50
    RETURN array of records
```

## 4. Health Prediction Engine

### Description
Rule-based system that generates personalized health advice based on detected items and user profile.

### Pseudocode
```
INPUT: fruit_name, ripeness, quantity, user_age, allergies
OUTPUT: Health advice and risk assessment

FUNCTION predict_health(input):
    LOAD rule_engine with 5 core rules:
        1. IF kiwi AND latex_allergy → risk=avoid
        2. IF banana.overripe AND histamine_issue → risk=avoid
        3. IF citrus AND age<5 → "Remove peel"
        4. IF avocado>3/day → "High calorie"
        5. IF apple AND diabetic → "Monitor sugar"
    
    APPLY rules to input
    CALCULATE nutrient_estimates
    RETURN {advice: string, risk: enum, nutrients: object}
```

## 5. Analytics Aggregation

### Description
Processes historical data to generate statistical insights and trends.

### Pseudocode
```
FUNCTION generate_analytics():
    FETCH last_30_days of detections
    CALCULATE:
        - top_5_items = GROUP_BY class_name ORDER_BY count DESC LIMIT 5
        - daily_counts = GROUP_BY date COUNT detections
        - avg_confidence = AVG confidence GROUP_BY class_name
    
    RETURN {
        top_items: top_5_items,
        daily_trend: daily_counts,
        class_confidence: avg_confidence
    }
```

## 6. Model Loading and Initialization

### Description
Initializes machine learning models and dependencies at application startup.

### Pseudocode
```
FUNCTION initialize_models():
    TRY:
        LOAD YOLO model from yolov8n.pt
        LOAD classification model from detect.h5
        INITIALIZE face_detector with haarcascade
        INITIALIZE database connection
    CATCH exceptions:
        LOG error and continue with reduced functionality
    
    RETURN initialization_status
```

## 7. Image Preprocessing Pipeline

### Description
Standardized image enhancement for consistent detection accuracy across different input sources.

### Pseudocode
```
FUNCTION preprocess_image(image_path):
    img = LOAD image with OpenCV
    RESIZE to 640×480 maintaining aspect ratio
    CONVERT to LAB color space
    APPLY CLAHE to L channel (clipLimit=3.0)
    CONVERT back to BGR
    ADJUST brightness/contrast (alpha=1.2, beta=10)
    SAVE enhanced image
    RETURN success_status
```

## 8. Confidence Filtering

### Description
Filters detection results based on confidence thresholds to reduce false positives.

### Pseudocode
```
FUNCTION filter_detections(detections):
    filtered = []
    FOR detection in detections:
        IF detection.confidence >= 0.5:
            IF detection.bbox.area >= 100:
                IF is_fruit_or_vegetable(detection.class_name):
                    ADD detection to filtered
    RETURN filtered
```

## Key Implementation Details

1. **Performance Optimization**: Process every 3rd frame to maintain real-time performance
2. **Confidence Threshold**: 0.5 for balanced precision/recall trade-off
3. **Image Size Limits**: Max 640×480 to control processing time
4. **Storage Strategy**: SQLite for simplicity with indexing on timestamp/class
5. **Validation**: Strict file type/size checking for security
6. **Error Handling**: Graceful degradation when models fail to load
7. **Cross-platform**: Thread-based timeouts instead of Unix signals

These components form the core functionality of the fruit and vegetable detection system, providing real-time webcam detection, image upload processing, historical tracking, health insights, and analytical capabilities.