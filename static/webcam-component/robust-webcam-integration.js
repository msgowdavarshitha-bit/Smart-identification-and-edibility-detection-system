class RobustWebcamIntegration {
    constructor(containerId) {
        console.log('Initializing Robust Webcam Integration with container:', containerId);
        
        this.containerId = containerId;
        this.stream = null;
        this.realTimeDetectionActive = false;
        this.detectionInterval = null;
        this.onCaptureCallback = null;
        this.onCancelCallback = null;
        
        // Create container if it doesn't exist
        this.container = document.getElementById(containerId);
        if (!this.container) {
            this.container = document.createElement('div');
            this.container.id = containerId;
            document.body.appendChild(this.container);
        }
        
        // Set up the webcam UI
        this.setupUI();
        
        // Set up event listeners
        this.setupEventListeners();
        
        console.log('Robust Webcam Integration initialized');
    }
    
    setupUI() {
        // Clear container
        this.container.innerHTML = '';
        
        // Set container styles
        this.container.style.position = 'relative';
        this.container.style.width = '100%';
        this.container.style.height = 'auto';
        this.container.style.borderRadius = '8px';
        this.container.style.overflow = 'hidden';
        this.container.style.backgroundColor = '#000';
        this.container.style.marginBottom = '1rem';
        
        // Create video element
        this.videoElement = document.createElement('video');
        this.videoElement.id = 'robust-webcam-video';
        this.videoElement.autoplay = true;
        this.videoElement.playsInline = true;
        this.videoElement.muted = true;
        this.videoElement.style.width = '100%';
        this.videoElement.style.display = 'block';
        
        // Create canvas for frame capture
        this.canvasElement = document.createElement('canvas');
        this.canvasElement.id = 'robust-webcam-canvas';
        this.canvasElement.style.display = 'none';
        
        // Create capture canvas for higher quality photos
        this.captureCanvasElement = document.createElement('canvas');
        this.captureCanvasElement.id = 'robust-capture-canvas';
        this.captureCanvasElement.style.display = 'none';
        
        // Create controls container
        const controlsDiv = document.createElement('div');
        controlsDiv.id = 'robust-webcam-controls';
        controlsDiv.style.position = 'absolute';
        controlsDiv.style.bottom = '10px';
        controlsDiv.style.left = '0';
        controlsDiv.style.right = '0';
        controlsDiv.style.display = 'flex';
        controlsDiv.style.justifyContent = 'center';
        controlsDiv.style.gap = '10px';
        controlsDiv.style.padding = '10px';
        
        // Create start camera button
        const startBtn = document.createElement('button');
        startBtn.id = 'robust-start-camera';
        startBtn.innerHTML = '<i class="fas fa-video"></i> Start Camera';
        startBtn.className = 'btn btn-success';
        startBtn.style.zIndex = '10';
        
        // Create capture photo button
        const captureBtn = document.createElement('button');
        captureBtn.id = 'robust-capture-photo';
        captureBtn.innerHTML = '<i class="fas fa-camera"></i> Capture Photo';
        captureBtn.className = 'btn btn-primary';
        captureBtn.style.zIndex = '10';
        captureBtn.disabled = true;
        
        // Create close button
        const closeBtn = document.createElement('button');
        closeBtn.id = 'robust-close-camera';
        closeBtn.innerHTML = '<i class="fas fa-times"></i> Close';
        closeBtn.className = 'btn btn-danger';
        closeBtn.style.zIndex = '10';
        
        // Create message display
        const messageDiv = document.createElement('div');
        messageDiv.id = 'robust-webcam-message';
        messageDiv.style.position = 'absolute';
        messageDiv.style.top = '10px';
        messageDiv.style.left = '0';
        messageDiv.style.right = '0';
        messageDiv.style.textAlign = 'center';
        messageDiv.style.color = 'white';
        messageDiv.style.backgroundColor = 'rgba(0,0,0,0.5)';
        messageDiv.style.padding = '5px';
        messageDiv.style.fontSize = '14px';
        messageDiv.style.display = 'none';
        messageDiv.style.zIndex = '10';
        
        // Add elements to container
        controlsDiv.appendChild(startBtn);
        controlsDiv.appendChild(captureBtn);
        controlsDiv.appendChild(closeBtn);
        
        this.container.appendChild(this.videoElement);
        this.container.appendChild(this.canvasElement);
        this.container.appendChild(this.captureCanvasElement);
        this.container.appendChild(controlsDiv);
        this.container.appendChild(messageDiv);
        
        console.log('Webcam UI setup complete');
    }
    
    setupEventListeners() {
        const startBtn = document.getElementById('robust-start-camera');
        const captureBtn = document.getElementById('robust-capture-photo');
        const closeBtn = document.getElementById('robust-close-camera');
        
        if (startBtn) {
            startBtn.addEventListener('click', () => {
                console.log('Start camera button clicked');
                this.startCamera();
            });
        }
        
        if (captureBtn) {
            captureBtn.addEventListener('click', () => {
                console.log('Capture photo button clicked');
                this.capturePhoto();
            });
        }
        
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                console.log('Close camera button clicked');
                this.close();
            });
        }
        
        console.log('Event listeners setup');
    }
    
    showMessage(message) {
        const messageDiv = document.getElementById('robust-webcam-message');
        if (messageDiv) {
            messageDiv.textContent = message;
            messageDiv.style.display = 'block';
            
            // Auto-hide message after 5 seconds
            setTimeout(() => {
                if (messageDiv.style.display === 'block') {
                    messageDiv.style.display = 'none';
                }
            }, 5000);
        }
    }
    
    showError(message) {
        const messageDiv = document.getElementById('robust-webcam-message');
        if (messageDiv) {
            messageDiv.textContent = `Error: ${message}`;
            messageDiv.style.display = 'block';
            messageDiv.style.backgroundColor = 'rgba(255,0,0,0.7)';
            
            // Auto-hide error message after 10 seconds
            setTimeout(() => {
                if (messageDiv.style.display === 'block') {
                    messageDiv.style.display = 'none';
                    messageDiv.style.backgroundColor = 'rgba(0,0,0,0.5)';
                }
            }, 10000);
        }
    }
    
    // Start the webcam with multiple fallback strategies
    async startCamera() {
        console.log('Starting camera');
        
        try {
            // Show loading message
            this.showMessage('Accessing camera...');
            
            // Try multiple constraint options for better compatibility
            const constraintsOptions = [
                // Environment-facing camera first
                { video: { facingMode: 'environment' } },
                // User-facing camera
                { video: { facingMode: 'user' } },
                // Specific resolution constraints
                { video: { width: { ideal: 1280 }, height: { ideal: 720 } } },
                { video: { width: { ideal: 640 }, height: { ideal: 480 } } },
                // Basic video constraint as fallback
                { video: true }
            ];
            
            let stream = null;
            let lastError = null;
            
            // Try each constraint option until one works
            for (const constraints of constraintsOptions) {
                try {
                    console.log('Trying constraints:', constraints);
                    stream = await navigator.mediaDevices.getUserMedia(constraints);
                    console.log('Successfully accessed camera with constraints:', constraints);
                    break;
                } catch (error) {
                    console.warn('Constraint failed:', constraints, error);
                    lastError = error;
                }
            }
            
            // If all constraints failed, throw the last error
            if (!stream) {
                throw lastError || new Error('Could not access camera with any constraint options');
            }
            
            this.stream = stream;
            
            // Set up video stream
            if (this.videoElement) {
                this.videoElement.srcObject = this.stream;
                
                // Enable capture button when video is ready
                this.videoElement.onloadedmetadata = () => {
                    console.log('Video metadata loaded');
                    const captureBtn = document.getElementById('robust-capture-photo');
                    if (captureBtn) {
                        captureBtn.disabled = false;
                    }
                    const startBtn = document.getElementById('robust-start-camera');
                    if (startBtn) {
                        startBtn.disabled = true;
                    }
                    this.showMessage('Camera ready! Point at a fruit or vegetable and click Capture Photo.');
                    
                    // Start real-time detection
                    this.startRealTimeDetection();
                };
                
                // Handle video play errors
                this.videoElement.onerror = (e) => {
                    console.error('Video element error:', e);
                    this.showError('Error playing video stream. Please try again.');
                };
            } else {
                throw new Error('Video element not found');
            }
            
        } catch (error) {
            console.error('Error accessing camera:', error);
            this.showError(`Could not access the camera: ${error.message || error}. Please check permissions and try again.`);
        }
    }
    
    // Start real-time detection
    startRealTimeDetection() {
        console.log('Starting real-time detection');
        this.realTimeDetectionActive = true;
        
        // Capture and send frames for detection at regular intervals
        this.detectionInterval = setInterval(async () => {
            if (this.realTimeDetectionActive && this.videoElement && !this.videoElement.paused) {
                try {
                    // Capture frame
                    this.canvasElement.width = this.videoElement.videoWidth || 640;
                    this.canvasElement.height = this.videoElement.videoHeight || 480;
                    
                    const ctx = this.canvasElement.getContext('2d');
                    if (!ctx) return;
                    
                    ctx.drawImage(this.videoElement, 0, 0, this.canvasElement.width, this.canvasElement.height);
                    
                    // Convert to data URL
                    const imageData = this.canvasElement.toDataURL('image/jpeg', 0.8);
                    
                    // Check if we should use Gemini API
                    const useGemini = document.getElementById('useGemini') && document.getElementById('useGemini').checked;
                    
                    // Send to backend for detection with timeout handling
                    try {
                        // Create a promise that rejects after a timeout
                        const timeoutPromise = new Promise((_, reject) => {
                            setTimeout(() => reject(new Error('Real-time detection timeout')), 10000); // 10 second timeout
                        });
                        
                        // Create the detection promise
                        const detectionPromise = this.sendToBackend(imageData, useGemini);
                        
                        // Race the promises
                        const result = await Promise.race([detectionPromise, timeoutPromise]);
                        
                        // Process result
                        if (result.success && result.detection) {
                            console.log('Real-time detection result:', result.detection);
                            // Update UI with detection results - pass result directly, not imageData
                            if (this.onCaptureCallback) {
                                this.onCaptureCallback(null, result);
                            }
                        } else if (result.message) {
                            console.log('No detection in real-time:', result.message);
                            // Still call the callback to update UI with "no detection" message
                            if (this.onCaptureCallback) {
                                this.onCaptureCallback(null, result);
                            }
                        }
                    } catch (error) {
                        console.error('Error in real-time detection:', error);
                        // Still call the callback to update UI with error message
                        if (this.onCaptureCallback) {
                            this.onCaptureCallback(null, {
                                success: false,
                                message: `Detection error: ${error.message || error}`
                            });
                        }
                    }
                } catch (error) {
                    console.error('Error in real-time detection loop:', error);
                }
            }
        }, 3000); // Capture every 3 seconds for real-time detection (increased from 2 seconds)
    }
    
    // Stop real-time detection
    stopRealTimeDetection() {
        console.log('Stopping real-time detection');
        this.realTimeDetectionActive = false;
        if (this.detectionInterval) {
            clearInterval(this.detectionInterval);
            this.detectionInterval = null;
        }
    }
    
    // Capture photo from the webcam with enhanced quality
    capturePhoto() {
        console.log('Capturing photo');
        
        if (!this.videoElement || !this.captureCanvasElement) {
            const errorMsg = 'Video or capture canvas element not found';
            console.error(errorMsg);
            this.showError(errorMsg);
            return;
        }
        
        try {
            // Stop real-time detection temporarily to prevent conflicts
            const wasRealTimeActive = this.realTimeDetectionActive;
            if (wasRealTimeActive) {
                this.stopRealTimeDetection();
            }
            
            // Set capture canvas dimensions to match video for better quality
            this.captureCanvasElement.width = this.videoElement.videoWidth || 1280;
            this.captureCanvasElement.height = this.videoElement.videoHeight || 720;
            
            console.log('Capture canvas dimensions:', this.captureCanvasElement.width, 'x', this.captureCanvasElement.height);
            
            const ctx = this.captureCanvasElement.getContext('2d');
            if (!ctx) {
                throw new Error('Could not get capture canvas context');
            }
            
            // Draw video frame to capture canvas with better quality settings
            ctx.imageSmoothingEnabled = true;
            ctx.imageSmoothingQuality = 'high';
            ctx.drawImage(
                this.videoElement, 
                0, 
                0, 
                this.captureCanvasElement.width, 
                this.captureCanvasElement.height
            );
            
            // Convert to data URL with high quality setting
            const imageData = this.captureCanvasElement.toDataURL('image/jpeg', 0.92); // Increased quality from 0.8 to 0.92
            
            console.log('Image captured successfully, data URL length:', imageData.length);
            this.showMessage('Photo captured! Processing...');
            
            // Add a timeout to prevent getting stuck in processing
            let processingTimeout = setTimeout(() => {
                console.warn('Processing timeout reached');
                this.showMessage('Processing taking too long. Please try again.');
                // Make sure to hide the detection status
                const detectionStatus = document.getElementById('detectionStatus');
                if (detectionStatus) {
                    detectionStatus.style.display = 'none';
                }
            }, 20000); // 20 second timeout
            
            // Call the capture callback
            if (this.onCaptureCallback) {
                console.log('Calling capture callback');
                // Call the callback and handle any errors
                try {
                    // We don't await here because we want to return immediately
                    // But we do catch any errors that might bubble up
                    Promise.resolve(this.onCaptureCallback(imageData))
                        .then(() => {
                            // Clear the timeout if processing completes successfully
                            clearTimeout(processingTimeout);
                        })
                        .catch(error => {
                            console.error('Capture callback error:', error);
                            clearTimeout(processingTimeout);
                            this.showMessage('Processing failed. Please try again.');
                            // Make sure to hide the detection status
                            const detectionStatus = document.getElementById('detectionStatus');
                            if (detectionStatus) {
                                detectionStatus.style.display = 'none';
                            }
                        });
                } catch (error) {
                    console.error('Error calling capture callback:', error);
                    clearTimeout(processingTimeout);
                    this.showMessage('Processing failed. Please try again.');
                    // Make sure to hide the detection status
                    const detectionStatus = document.getElementById('detectionStatus');
                    if (detectionStatus) {
                        detectionStatus.style.display = 'none';
                    }
                }
            } else {
                console.warn('No capture callback registered');
                clearTimeout(processingTimeout);
                this.showMessage('Processing failed. Please try again.');
            }
            
            // Restart real-time detection if it was active
            if (wasRealTimeActive) {
                setTimeout(() => {
                    this.startRealTimeDetection();
                }, 1000);
            }
            
        } catch (error) {
            console.error('Error capturing photo:', error);
            this.showError(`Error capturing photo: ${error.message || error}`);
            // Make sure to hide the processing message on error
            const detectionStatus = document.getElementById('detectionStatus');
            if (detectionStatus) {
                detectionStatus.style.display = 'none';
            }
        }
    }

    // Close the webcam
    close() {
        console.log('Closing webcam');
        
        // Stop real-time detection
        this.stopRealTimeDetection();
        
        // Stop all tracks
        if (this.stream) {
            try {
                this.stream.getTracks().forEach(track => {
                    console.log('Stopping track:', track.kind);
                    track.stop();
                });
                this.stream = null;
                console.log('All tracks stopped');
            } catch (error) {
                console.error('Error stopping tracks:', error);
            }
        }
        
        // Remove the container from DOM
        if (this.container) {
            try {
                this.container.remove();
                this.container = null;
                console.log('Webcam container removed');
            } catch (error) {
                console.error('Error removing container:', error);
            }
        }
        
        // Call the cancel callback if it wasn't already called
        if (this.onCancelCallback) {
            try {
                console.log('Calling cancel callback');
                this.onCancelCallback();
            } catch (error) {
                console.error('Error in cancel callback:', error);
            }
        }
    }

    // Send captured image to backend
    async sendToBackend(imageData, useGemini = false) {
        try {
            console.log('Sending image to backend');
            
            // Convert data URL to Blob
            const blob = this.dataURLToBlob(imageData);
            
            // Create FormData
            const formData = new FormData();
            formData.append('image', blob, 'webcam_capture.jpg');
            formData.append('fruits_only', '1');
            
            // Determine which endpoint to use
            const endpoint = useGemini ? '/api/gemini_webcam_detect' : '/api/webcam_detect';
            
            // Create a promise that rejects after a timeout
            const timeoutPromise = new Promise((_, reject) => {
                setTimeout(() => reject(new Error('Request timeout - server took too long to respond')), 15000); // 15 second timeout
            });
            
            // Create the fetch promise
            const fetchPromise = fetch(endpoint, {
                method: 'POST',
                body: formData
            });
            
            // Race the fetch promise against the timeout
            const response = await Promise.race([fetchPromise, timeoutPromise]);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const result = await response.json();
            console.log('Backend response received:', result);
            return result;
        } catch (error) {
            console.error('Error sending image to backend:', error);
            // Return a standardized error response
            return {
                success: false,
                error: error.message || 'Failed to process image',
                message: error.message || 'Failed to process image. Please try again.'
            };
        }
    }

    // Convert data URL to Blob
    dataURLToBlob(dataURL) {
        const arr = dataURL.split(',');
        const mime = arr[0].match(/:(.*?);/)[1];
        const bstr = atob(arr[1]);
        let n = bstr.length;
        const u8arr = new Uint8Array(n);
        
        while (n--) {
            u8arr[n] = bstr.charCodeAt(n);
        }
        
        return new Blob([u8arr], { type: mime });
    }
}

// Export the class
window.RobustWebcamIntegration = RobustWebcamIntegration;