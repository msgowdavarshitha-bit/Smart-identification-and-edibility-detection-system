// Webcam integration with Flask backend
class WebcamIntegration {
    constructor() {
        this.stream = null;
        this.capturedImage = null;
        this.onCaptureCallback = null;
        this.onCancelCallback = null;
    }

    // Initialize the webcam component
    init(onCapture, onCancel) {
        this.onCaptureCallback = onCapture;
        this.onCancelCallback = onCancel;
        
        // Check if mediaDevices is available
        if (!navigator.mediaDevices) {
            const errorMsg = 'Media devices not supported in your browser. Please try a different browser or check permissions.';
            console.error(errorMsg);
            alert(errorMsg);
            if (this.onCancelCallback) {
                this.onCancelCallback();
            }
            return;
        }
        
        // Create container for the webcam component
        const container = document.createElement('div');
        container.id = 'webcam-component-container';
        container.className = 'webcam-component-wrapper';
        document.body.appendChild(container);
        
        // Render the webcam component
        this.renderWebcamComponent();
    }

    // Render the webcam component
    renderWebcamComponent() {
        const container = document.getElementById('webcam-component-container');
        if (container) {
            container.innerHTML = `
                <div class="webcam-overlay">
                    <div class="webcam-modal">
                        <div id="webcam-root"></div>
                    </div>
                </div>
            `;
            
            // Load the React component
            this.loadWebcamComponent();
        }
    }

    // Load and render the React webcam component
    loadWebcamComponent() {
        // This would typically involve loading React and ReactDOM,
        // then rendering the component. For simplicity, we'll simulate it.
        console.log('Loading webcam component...');
        
        // In a real implementation, you would:
        // 1. Load React and ReactDOM
        // 2. Import the WebcamComponent
        // 3. Render it to the DOM
        
        // For now, we'll just show a simplified version
        this.setupSimplifiedWebcam();
    }

    // Simplified webcam implementation for browsers that might not support React
    setupSimplifiedWebcam() {
        const root = document.getElementById('webcam-root');
        if (root) {
            root.innerHTML = `
                <div class="webcam-container">
                    <div class="webcam-header">
                        <h2>Camera</h2>
                        <button class="webcam-close-btn" id="close-webcam">
                            <i class="fas fa-times"></i>
                        </button>
                    </div>
                    <div class="webcam-feed-container">
                        <video id="webcam-video" autoplay playsinline class="webcam-feed"></video>
                        <canvas id="webcam-canvas" style="display: none;"></canvas>
                    </div>
                    <div class="webcam-controls">
                        <button class="webcam-btn" id="start-camera">
                            <i class="fas fa-video"></i> Start Camera
                        </button>
                        <button class="webcam-btn" id="capture-photo" disabled>
                            Capture Photo
                        </button>
                    </div>
                </div>
            `;
            
            // Load CSS
            this.loadWebcamCSS();
            
            // Add event listeners after a small delay to ensure DOM is ready
            setTimeout(() => {
                this.attachEventListeners();
            }, 100);
        } else {
            console.error('Webcam root element not found');
            if (this.onCancelCallback) {
                this.onCancelCallback();
            }
        }
    }

    // Attach event listeners to webcam controls
    attachEventListeners() {
        const startButton = document.getElementById('start-camera');
        const captureButton = document.getElementById('capture-photo');
        const closeButton = document.getElementById('close-webcam');

        if (startButton) {
            startButton.addEventListener('click', () => {
                console.log('Start camera button clicked');
                this.startCamera();
            });
        } else {
            console.error('Start camera button not found');
        }

        if (captureButton) {
            captureButton.addEventListener('click', () => {
                console.log('Capture photo button clicked');
                this.capturePhoto();
            });
        } else {
            console.error('Capture photo button not found');
        }

        if (closeButton) {
            closeButton.addEventListener('click', () => {
                console.log('Close webcam button clicked');
                this.closeWebcam();
            });
        } else {
            console.error('Close webcam button not found');
        }
    }

    // Load CSS for the webcam component
    loadWebcamCSS() {
        // Check if CSS is already loaded
        const existingLink = document.querySelector('link[href*="webcam.css"]');
        if (!existingLink) {
            const link = document.createElement('link');
            link.rel = 'stylesheet';
            link.href = '/static/webcam-component/webcam.css';
            document.head.appendChild(link);
        }
    }

    // Start the camera with fallback options
    async startCamera() {
        try {
            // Try multiple constraint options for better compatibility
            const constraintsOptions = [
                { video: { facingMode: 'environment' }, audio: false },
                { video: { facingMode: 'user' }, audio: false },
                { video: { width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false },
                { video: true, audio: false }
            ];

            let stream = null;
            let error = null;
            
            // Try each constraint option until one works
            for (const constraints of constraintsOptions) {
                try {
                    stream = await navigator.mediaDevices.getUserMedia(constraints);
                    console.log('Camera accessed successfully with constraints:', constraints);
                    break;
                } catch (err) {
                    error = err;
                    console.warn('Failed to access camera with constraints:', constraints, err);
                }
            }

            if (!stream) {
                throw error || new Error('Unable to access camera with any constraint options');
            }

            this.stream = stream;
            
            const video = document.getElementById('webcam-video');
            if (video) {
                video.srcObject = this.stream;
                
                // Wait for video to load metadata
                video.onloadedmetadata = () => {
                    console.log('Video metadata loaded');
                    document.getElementById('capture-photo').disabled = false;
                    document.getElementById('start-camera').disabled = true;
                };
                
                // Also enable buttons immediately for better UX
                document.getElementById('capture-photo').disabled = false;
                document.getElementById('start-camera').disabled = true;
            }
        } catch (error) {
            console.error('Error accessing camera:', error);
            alert(`Could not access the camera. Please check permissions and ensure your browser supports camera access.\n\nError: ${error.message || error}`);
        }
    }

    // Capture photo from the webcam
    capturePhoto() {
        console.log('Attempting to capture photo');
        const video = document.getElementById('webcam-video');
        const canvas = document.getElementById('webcam-canvas');
        
        if (video && canvas) {
            console.log('Video and canvas elements found');
            
            // Set canvas dimensions
            canvas.width = video.videoWidth || video.offsetWidth || 640;
            canvas.height = video.videoHeight || video.offsetHeight || 480;
            
            console.log('Canvas dimensions set to:', canvas.width, 'x', canvas.height);
            
            const ctx = canvas.getContext('2d');
            if (ctx) {
                // Draw video frame to canvas
                ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
                
                // Convert to data URL
                const imageData = canvas.toDataURL('image/jpeg', 0.8);
                this.capturedImage = imageData;
                
                console.log('Image captured successfully');
                
                // Call the capture callback
                if (this.onCaptureCallback) {
                    console.log('Calling capture callback');
                    this.onCaptureCallback(imageData);
                }
            } else {
                console.error('Could not get canvas context');
                alert('Error: Could not capture image. Canvas context unavailable.');
            }
        } else {
            console.error('Video or canvas element not found');
            alert('Error: Could not capture image. Video or canvas element missing.');
        }
    }

    // Close the webcam
    closeWebcam() {
        console.log('Closing webcam');
        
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
        
        // Remove the container
        const container = document.getElementById('webcam-component-container');
        if (container) {
            try {
                container.remove();
                console.log('Webcam container removed');
            } catch (error) {
                console.error('Error removing container:', error);
            }
        }
        
        // Call the cancel callback
        if (this.onCancelCallback) {
            try {
                console.log('Calling cancel callback');
                this.onCancelCallback();
            } catch (error) {
                console.error('Error in cancel callback:', error);
            }
        }
    }

    // Send captured image to Flask backend for detection
    async sendToBackend(imageData) {
        try {
            // Convert data URL to Blob
            const blob = await this.dataURLToBlob(imageData);
            
            // Create FormData
            const formData = new FormData();
            formData.append('image', blob, 'webcam_capture.jpg');
            formData.append('fruits_only', '1');
            
            // Send to Flask backend
            const response = await fetch('/api/webcam_detect', {
                method: 'POST',
                body: formData
            });
            
            const result = await response.json();
            return result;
        } catch (error) {
            console.error('Error sending image to backend:', error);
            throw error;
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
window.WebcamIntegration = WebcamIntegration;