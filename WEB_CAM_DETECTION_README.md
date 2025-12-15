# Webcam Fruit & Vegetable Detection Components

This package provides two JavaScript components for detecting fruits and vegetables using a webcam:

1. **Basic Webcam Detector** - A lightweight component with simulated detection
2. **Advanced Webcam Detector** - A TensorFlow.js powered component for real detection

## Files Included

- `webcam-detector.js` - Basic implementation with simulated detection
- `webcam-detector-example.html` - Complete HTML example using the basic detector
- `advanced-webcam-detector.js` - TensorFlow.js powered implementation
- `WEB_CAM_DETECTION_README.md` - This file

## Basic Webcam Detector

### Features
- Simple JavaScript class implementation
- No external dependencies
- Simulated detection for demonstration
- Easy to integrate into any web project

### Usage

1. Include the script in your HTML:
```html
<script src="webcam-detector.js"></script>
```

2. Initialize and use the detector:
```javascript
// Create an instance
const detector = new WebcamDetector();

// Initialize with options
detector.init({
  videoElementId: 'video',  // ID of your video element
  onDetection: (results, imageData) => {
    console.log('Detection results:', results);
    // Handle detection results here
  }
});

// Start the camera
await detector.startCamera();

// Perform detection
await detector.detect();

// Stop the camera when done
detector.stopCamera();
```

### API Reference

#### Constructor
```javascript
const detector = new WebcamDetector();
```

#### Methods

- `init(options)` - Initialize the detector
  - `options.videoElementId` (string) - ID of the video element (default: 'video')
  - `options.onDetection` (function) - Callback when detection completes

- `startCamera()` - Start the webcam stream (returns Promise)
- `stopCamera()` - Stop the webcam stream
- `detect()` - Capture frame and perform detection (returns Promise)
- `setOnDetectionCallback(callback)` - Set detection callback

#### Detection Results Object
```javascript
{
  produce_name: "Apple",         // Name of detected produce
  produce_type: "fruit",         // Type: "fruit" or "vegetable"
  ripeness: "ripe",              // Ripeness level: "unripe", "ripe", or "overripe"
  confidence: 0.95,              // Confidence score (0.0 - 1.0)
  timestamp: "2023-05-01T10:00:00.000Z"  // ISO timestamp
}
```

## Advanced Webcam Detector

### Features
- TensorFlow.js integration for real detection
- Fallback to simulated detection when models aren't available
- More accurate results when properly configured

### Usage

1. Include TensorFlow.js and the advanced detector:
```html
<script src="https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@latest/dist/tf.min.js"></script>
<script src="advanced-webcam-detector.js"></script>
```

2. Initialize and use:
```javascript
// Create an instance
const detector = new AdvancedWebcamDetector();

// Initialize with options
detector.init({
  videoElementId: 'video',  // ID of your video element
  modelPath: '/models',     // Path to your TF.js models
  onDetection: (results, imageData) => {
    console.log('Detection results:', results);
    // Handle detection results here
  }
});

// Load models (optional but recommended)
await detector.loadModels();

// Start the camera
await detector.startCamera();

// Perform detection
await detector.detect();

// Stop the camera when done
detector.stopCamera();
```

## Integration with Existing Projects

### React Integration
```jsx
import { useEffect, useRef } from 'react';
import WebcamDetector from './webcam-detector';

function ProduceDetector() {
  const detectorRef = useRef(null);

  useEffect(() => {
    detectorRef.current = new WebcamDetector();
    
    detectorRef.current.init({
      videoElementId: 'webcam-video',
      onDetection: (results) => {
        console.log('Detected:', results);
        // Update your component state here
      }
    });

    return () => {
      if (detectorRef.current) {
        detectorRef.current.stopCamera();
      }
    };
  }, []);

  const startDetection = async () => {
    const success = await detectorRef.current.startCamera();
    if (success) {
      console.log('Camera started');
    }
  };

  const detectProduce = async () => {
    const results = await detectorRef.current.detect();
    console.log('Results:', results);
  };

  return (
    <div>
      <video id="webcam-video" autoPlay playsInline />
      <button onClick={startDetection}>Start Camera</button>
      <button onClick={detectProduce}>Detect Produce</button>
    </div>
  );
}

export default ProduceDetector;
```

### Vue Integration
```vue
<template>
  <div>
    <video id="webcam-video" autoplay playsinline></video>
    <button @click="startCamera">Start Camera</button>
    <button @click="detectProduce">Detect Produce</button>
    <div v-if="results">
      <p>Name: {{ results.produce_name }}</p>
      <p>Type: {{ results.produce_type }}</p>
      <p>Ripeness: {{ results.ripeness }}</p>
    </div>
  </div>
</template>

<script>
import WebcamDetector from './webcam-detector';

export default {
  data() {
    return {
      detector: null,
      results: null
    };
  },
  mounted() {
    this.detector = new WebcamDetector();
    this.detector.init({
      videoElementId: 'webcam-video',
      onDetection: (results) => {
        this.results = results;
      }
    });
  },
  methods: {
    async startCamera() {
      const success = await this.detector.startCamera();
      if (success) {
        console.log('Camera started');
      }
    },
    async detectProduce() {
      const results = await this.detector.detect();
      console.log('Results:', results);
    }
  },
  beforeUnmount() {
    if (this.detector) {
      this.detector.stopCamera();
    }
  }
};
</script>
```

## Setting Up Real Detection Models

To enable real fruit and vegetable detection, you'll need to:

1. Train models using the provided Python scripts in `ml-training/`
2. Convert models to TensorFlow.js format using `convert_to_tfjs.py`
3. Place the converted models in a `models/` directory with this structure:
```
models/
├── classification/
│   ├── model.json
│   ├── group1-shard1of1.bin
│   └── class_names.json
└── ripeness/
    ├── model.json
    └── group1-shard1of1.bin
```

4. Serve the models from your web server at `/models/` (or configure the path)

## Browser Compatibility

These components work in all modern browsers that support:
- MediaDevices API (getUserMedia)
- Canvas API
- ES6 Promises and async/await
- Modern JavaScript features

Tested browsers:
- Chrome 70+
- Firefox 65+
- Safari 12+
- Edge 79+

## Troubleshooting

### Camera Access Issues
- Ensure your page is served over HTTPS (or localhost for development)
- Check browser permissions for camera access
- Verify no other applications are using the camera

### Model Loading Issues
- Ensure model files are correctly placed and accessible
- Check browser console for CORS errors
- Verify model.json files reference the correct binary files

### Performance Issues
- Reduce video resolution in the `startCamera()` method
- Use Web Workers for heavy processing (advanced)
- Consider using WebGL backend for TensorFlow.js

## License

This code is provided as part of the Edible Guide AI project. See the main project LICENSE file for details.