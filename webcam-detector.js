/**
 * Webcam Fruit & Vegetable Detector
 * Standalone component for detecting fruits and vegetables using webcam
 */

class WebcamDetector {
  constructor() {
    this.video = null;
    this.canvas = null;
    this.stream = null;
    this.isStreaming = false;
    this.onDetectionCallback = null;
  }

  /**
   * Initialize the webcam detector
   * @param {Object} options - Configuration options
   * @param {string} options.videoElementId - ID of the video element
   * @param {Function} options.onDetection - Callback function when detection is complete
   */
  init(options = {}) {
    this.videoElementId = options.videoElementId || 'video';
    this.onDetectionCallback = options.onDetection || (() => {});
    
    // Create video element if it doesn't exist
    this.video = document.getElementById(this.videoElementId);
    if (!this.video) {
      this.video = document.createElement('video');
      this.video.id = this.videoElementId;
      this.video.autoplay = true;
      this.video.playsInline = true;
      document.body.appendChild(this.video);
    }

    // Create canvas for image processing
    this.canvas = document.createElement('canvas');
    this.canvas.style.display = 'none';
    document.body.appendChild(this.canvas);
  }

  /**
   * Start the webcam stream
   * @returns {Promise<boolean>} - True if successful, false otherwise
   */
  async startCamera() {
    try {
      this.stream = await navigator.mediaDevices.getUserMedia({
        video: { 
          facingMode: 'environment',
          width: { ideal: 1280 },
          height: { ideal: 720 }
        }
      });
      
      this.video.srcObject = this.stream;
      this.isStreaming = true;
      return true;
    } catch (error) {
      console.error('Error accessing camera:', error);
      return false;
    }
  }

  /**
   * Stop the webcam stream
   */
  stopCamera() {
    if (this.stream) {
      this.stream.getTracks().forEach(track => track.stop());
      this.stream = null;
      this.isStreaming = false;
    }
  }

  /**
   * Capture a frame from the webcam
   * @returns {string|null} - Base64 encoded image data or null if error
   */
  captureFrame() {
    if (!this.isStreaming) return null;

    try {
      this.canvas.width = this.video.videoWidth;
      this.canvas.height = this.video.videoHeight;
      
      const ctx = this.canvas.getContext('2d');
      ctx.drawImage(this.video, 0, 0);
      
      return this.canvas.toDataURL('image/jpeg', 0.8);
    } catch (error) {
      console.error('Error capturing frame:', error);
      return null;
    }
  }

  /**
   * Simulate detection (in a real implementation, this would use ML models)
   * @param {string} imageData - Base64 encoded image data
   * @returns {Object} - Detection results
   */
  simulateDetection(imageData) {
    // In a real implementation, this would use TensorFlow.js models
    // For demo purposes, we're returning simulated results
    
    const fruits = [
      'Apple', 'Banana', 'Orange', 'Strawberry', 'Grape', 
      'Watermelon', 'Pineapple', 'Mango', 'Kiwi', 'Peach'
    ];
    
    const vegetables = [
      'Carrot', 'Broccoli', 'Tomato', 'Cucumber', 'Bell Pepper',
      'Onion', 'Potato', 'Spinach', 'Lettuce', 'Corn'
    ];
    
    const ripenessLevels = ['Unripe', 'Ripe', 'Overripe'];
    
    // Randomly select produce type
    const isFruit = Math.random() > 0.5;
    const produceList = isFruit ? fruits : vegetables;
    const produceName = produceList[Math.floor(Math.random() * produceList.length)];
    
    // Random ripeness level
    const ripeness = ripenessLevels[Math.floor(Math.random() * ripenessLevels.length)];
    
    // Confidence score
    const confidence = (Math.random() * 0.5 + 0.5).toFixed(2); // 50-100%
    
    return {
      produce_name: produceName,
      produce_type: isFruit ? 'fruit' : 'vegetable',
      ripeness: ripeness,
      confidence: parseFloat(confidence),
      timestamp: new Date().toISOString()
    };
  }

  /**
   * Detect produce in the current frame
   * @returns {Object|null} - Detection results or null if error
   */
  async detect() {
    if (!this.isStreaming) {
      console.warn('Camera is not streaming');
      return null;
    }

    const imageData = this.captureFrame();
    if (!imageData) {
      console.warn('Failed to capture frame');
      return null;
    }

    // In a real implementation, this would process the image with ML models
    const results = this.simulateDetection(imageData);
    
    // Call the callback with results
    this.onDetectionCallback(results, imageData);
    
    return results;
  }

  /**
   * Set detection callback
   * @param {Function} callback - Function to call when detection completes
   */
  setOnDetectionCallback(callback) {
    this.onDetectionCallback = callback;
  }
}

// Export for use in other modules
if (typeof module !== 'undefined' && module.exports) {
  module.exports = WebcamDetector;
} else if (typeof window !== 'undefined') {
  window.WebcamDetector = WebcamDetector;
}