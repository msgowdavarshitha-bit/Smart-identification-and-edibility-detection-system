# Fruit & Vegetable Detection System

An advanced AI-powered platform that detects fruits and vegetables in real-time, evaluates ripeness and quality, and provides comprehensive nutritional insights. This system combines computer vision, machine learning, and nutritional science to deliver detailed information about produce.

## Table of Contents
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Webcam Detection](#webcam-detection)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Training Your Own Model](#training-your-own-model)
- [Contributing](#contributing)
- [License](#license)

## Features

### Core Detection Capabilities
- **AI Recognition**: Advanced YOLO-based object detection for accurate identification of 120+ fruits and vegetables
- **Ripeness Analysis**: Intelligent color and texture analysis to determine ripeness levels (unripe, ripe, overripe)
- **Quality Assessment**: Comprehensive quality evaluation detecting defects, mold, bruising with quality scores
- **Real-time Detection**: Live webcam detection capability for instant analysis

### Information & Insights
- **Nutritional Information**: Detailed nutrition facts including calories, vitamins, minerals, and dietary information
- **Health Alerts**: Important health warnings for allergies, medical conditions, and consumption advice
- **Comprehensive Database**: Rich information database with scientific names, origins, categories, and more
- **Seasonal Information**: Seasonal availability and storage recommendations

### User Experience
- **Voice Assistance**: Text-to-speech functionality for accessibility
- **Web Interface**: Responsive web application with intuitive UI
- **Detection History**: Track and review past detections
- **Analytics Dashboard**: Visualize detection statistics and trends

## Technology Stack

| Component | Technology |
|----------|------------|
| Backend | Python, Flask |
| AI/ML | TensorFlow, Keras, OpenCV, Ultralytics YOLO |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Database | SQLite (with MongoDB option) |
| Additional | NumPy, Pandas, Matplotlib, Plotly |

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Fruit-And-Vegetable-Detection.git
cd Fruit-And-Vegetable-Detection
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Download the dataset from [Kaggle](https://www.kaggle.com/moltean/fruits)

4. Ensure the following model files are in the project directory:
   - `detect.h5` (CNN model)
   - `best.pt` or `yolov8n.pt` (YOLO model)

### Windows-Specific Notes
- Use PowerShell for commands
- Ensure Windows PowerShell v5.1+ is installed
- For webcam access, run the application over HTTPS in production

## Usage

### Starting the Application

1. Run the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000`

### Main Pages

- **Home**: `/` - Overview of the system and features
- **Image Detection**: `/detect` - Upload images for analysis
- **Webcam Detection**: `/webcam` - Real-time detection using your camera
- **History**: `/history` - View past detections
- **Analytics**: `/analytics` - Statistical insights
- **Settings**: `/settings` - Configure system preferences

### Image Detection Process

1. Navigate to the detection page (`/detect`)
2. Upload an image of a fruit or vegetable
3. Click "Analyze Image"
4. View comprehensive results including:
   - Identification with confidence score
   - Ripeness analysis
   - Quality assessment
   - Nutritional information
   - Health alerts and benefits
   - Cooking and storage tips

### Webcam Detection Process

1. Navigate to the webcam page (`/webcam`)
2. Click "Start Webcam"
3. Point your camera at a fruit or vegetable
4. View real-time detections with:
   - Instant identification
   - Confidence scores
   - Ripeness and quality indicators
   - Voice announcements (optional)

## API Endpoints

### POST `/api/predict`
Analyze an uploaded image

**Request:**
- Form data with `image` file

**Response:**
```json
{
  "success": true,
  "detection": {
    "name": "Apple Red Delicious",
    "confidence": 0.95,
    "ripeness": {
      "level": "Ripe",
      "analysis": "Optimal ripeness for consumption"
    },
    "quality": {
      "level": "Excellent",
      "score": 0.92,
      "defects": []
    },
    "edibility_score": 92,
    "nutrition_info": {
      "calories": 52,
      "carbs": "13.8g",
      "fiber": "2.4g",
      "vitamins": "Vitamin C (4.6mg)"
    },
    "health_benefits": [
      "Rich in antioxidants",
      "Supports heart health"
    ],
    "health_alerts": [],
    "cooking_advice": "Best eaten fresh or in salads",
    "seasonal_info": {
      "current_season": "Fall",
      "peak_season": "Fall"
    }
  }
}
```

### GET `/api/webcam_feed`
Stream webcam feed with real-time detection overlays

### POST `/api/webcam_detect`
Analyze a webcam-captured image

### GET `/api/history`
Retrieve detection history

### GET `/api/analytics`
Get detection statistics and analytics

## Webcam Detection

The system provides two approaches for webcam detection:

### Browser-Based Detection
JavaScript components that use the device camera directly in the browser:
- Basic implementation with simulated detection
- Advanced TensorFlow.js powered real detection
- Works on all modern browsers with camera support

### Server-Based Detection
Python-based detection using OpenCV:
- Real-time video streaming with detection overlays
- Higher accuracy with server-side processing
- Requires proper camera permissions

### Webcam Troubleshooting
Common issues and solutions:
1. **Camera Permission Denied**: Ensure browser permissions are granted
2. **HTTPS Requirement**: Some browsers require HTTPS for camera access
3. **Lighting Issues**: Ensure adequate lighting for better detection
4. **Focus Problems**: Hold items closer to the camera for clearer images

## Project Structure

```
Fruit-And-Vegetable-Detection/
├── app.py                 # Main Flask application
├── model.py               # Detection model implementation
├── utils.py               # Utility functions
├── train.py               # Model training script
├── requirements.txt       # Python dependencies
├── detect.h5              # Trained CNN model
├── best.pt                # YOLO model weights
├── config.json            # Configuration file
├── fruits_datasets/       # Dataset folders
├── static/                # CSS, JS, images
│   ├── css/
│   ├── js/
│   └── webcam-component/  # Webcam detection components
├── templates/             # HTML templates
│   ├── detect.html        # Image detection page
│   ├── webcam.html        # Webcam detection page
│   └── ...                # Other pages
├── uploads/               # Uploaded images
└── README.md              # This file
```

## Configuration

The system can be configured through `config.json`:

```json
{
  "detection_confidence_threshold": 0.5,
  "max_image_size": 800,
  "voice_enabled": true,
  "use_mongodb": false
}
```

Environment variables can also be used:
- `DETECTION_CONFIDENCE_THRESHOLD`
- `MAX_IMAGE_SIZE`
- `VOICE_ENABLED`
- `USE_MONGODB`

## Training Your Own Model

### Data Preparation
1. Organize images in folders by class name
2. Ensure balanced dataset representation
3. Split into train/validation/test sets

### Training Process
1. Modify `train.py` for your dataset
2. Adjust hyperparameters as needed
3. Run training:
```bash
python train.py
```

### Model Evaluation
1. Use validation set to assess performance
2. Adjust confidence thresholds
3. Fine-tune for specific use cases

## Contributing

We welcome contributions to improve the Fruit & Vegetable Detection System!

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

### Areas for Improvement
- Add more fruits and vegetables to the database
- Improve detection accuracy for challenging cases
- Enhance UI/UX experience
- Optimize performance for mobile devices
- Add multilingual support

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Dataset provided by [Mihai Oltean](https://www.kaggle.com/moltean/fruits)
- Powered by TensorFlow, OpenCV, and Flask
- Inspired by the need for better food recognition and nutritional awareness

---

*For detailed technical documentation, see the individual component README files in the repository.*