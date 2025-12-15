import os
try:
    import numpy as np  # Optional at startup
except Exception:
    np = None
    pass
try:
    import cv2  # Optional at startup
except Exception:
    cv2 = None
    pass
import json
import logging
import time
import socket
from datetime import datetime
from flask import Flask, request, render_template, jsonify, Response, redirect
from werkzeug.utils import secure_filename
try:
    from gevent.pywsgi import WSGIServer  # Optional; not required for dev server
except Exception:
    WSGIServer = None
import threading

# Import our custom modules
from model import SmartDetectionModel
from utils import DatabaseManager, VoiceAssistant, ImageProcessor, ConfigManager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
# Reduce noisy logs from third-party libraries
try:
    logging.getLogger('werkzeug').setLevel(logging.WARNING)
    logging.getLogger('ultralytics').setLevel(logging.ERROR)
    logging.getLogger('tensorflow').setLevel(logging.ERROR)
    logging.getLogger('torch').setLevel(logging.ERROR)
except Exception:
    pass

app = Flask(__name__)

# Initialize components
config = ConfigManager()
db_manager = DatabaseManager(use_mongodb=bool(config.get('use_mongodb', False)))
voice_assistant = VoiceAssistant()
smart_model = SmartDetectionModel()

# Ensure upload directory exists
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(img_path):
    """Preprocess the image for prediction"""
    try:
        if cv2 is None or np is None:
            raise RuntimeError("Required image libraries not available (install opencv-python and numpy)")
        # Read image using OpenCV
        img = cv2.imread(img_path)
        if img is None:
            raise ValueError("Could not read image file")
        
        # Convert BGR to RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Resize image
        img = cv2.resize(img, (64, 64))
        
        # Convert to array and normalize
        x = np.array(img)
        x = x.astype('float32')
        x = x / 255.0
        
        # Add batch dimension
        x = np.expand_dims(x, axis=0)
        return x
    except Exception as e:
        logger.error(f"Error preprocessing image: {str(e)}")
        raise

@app.route('/')
def home():
    """Home page with system overview"""
    return render_template('home.html')

@app.route('/detect')
def detect():
    """Main detection page"""
    return render_template('detect.html')

@app.route('/webcam')
def webcam():
    """Webcam detection page"""
    return render_template('webcam.html')

@app.route('/webcam-test')
def webcam_test():
    """Webcam test page for debugging"""
    return render_template('webcam_test.html')

@app.route('/webcam-debug')
def webcam_debug():
    """Comprehensive webcam debug tool"""
    return render_template('webcam_debug.html')

@app.route('/history')
def history():
    """Detection history page"""
    return render_template('history.html')

@app.route('/analytics')
def analytics():
    """Analytics dashboard"""
    return render_template('analytics.html')

@app.route('/settings')
def settings():
    """Settings page"""
    return render_template('settings.html')

@app.route('/health-predictor')
def health_predictor():
    """Health Predictor home page"""
    return render_template('health_predictor/index.html')

@app.route('/health-predictor/about')
def health_predictor_about():
    """Health Predictor about page"""
    return render_template('health_predictor/about.html')

@app.route('/health-predictor/login', methods=['GET', 'POST'])
def health_predictor_login():
    """Health Predictor login page"""
    if request.method == 'POST':
        # For now, redirect to prediction page without authentication
        return redirect('/health-predictor/predict-page')
    return render_template('health_predictor/Login.html')

@app.route('/health-predictor/predict-page')
def health_predictor_predict_page():
    """Health Predictor prediction form page"""
    return render_template('health_predictor/Prediction.html')

@app.route('/health-predictor/predict', methods=['POST'])
def health_predictor_predict():
    """Health Predictor prediction endpoint"""
    try:
        # Get form data
        name = request.form.get('name', '')
        gender = request.form.get('gender', '')
        age = request.form.get('age', '')
        weight = request.form.get('weight', '')
        blood_group = request.form.get('blood_group', '')
        bp = request.form.get('bp', '')
        hemo = request.form.get('hemo', '')
        sugar = request.form.get('sugar', '')
        platelets = request.form.get('platelets', '')
        wbc = request.form.get('wbc', '')
        rbc = request.form.get('rbc', '')
        hemocratic = request.form.get('hemocratic', '')
        cholesterol = request.form.get('cholesterol', '')
        ldl = request.form.get('LDL', '')
        hdl = request.form.get('HDL', '')
        triglycerides = request.form.get('triglycerides', '')
        protein = request.form.get('protein', '')
        
        # For demonstration, we'll create mock results
        # In a real application, you would process this data with your ML model
        import random
        
        # Mock prediction logic
        health_score = random.uniform(0.6, 0.95)
        class4 = "Healthy" if health_score > 0.8 else "UnHealthy"
        score_dt = f"{health_score:.2f}"
        
        # Mock disease recommendations
        diseases = [
            "Hypertension",
            "Diabetes Type 2",
            "High Cholesterol"
        ] if health_score < 0.8 else [
            "Maintain Current Health",
            "Regular Checkups",
            "Balanced Diet"
        ]
        
        # Mock food recommendations
        foods = [
            "Leafy Greens",
            "Berries",
            "Nuts and Seeds",
            "Whole Grains"
        ]
        
        # Mock values for conditional recommendations with safe defaults
        try:
            weight2 = float(weight) if weight and weight.replace('.', '').isdigit() else 70
        except:
            weight2 = 70
            
        try:
            age2 = float(age) if age and age.replace('.', '').isdigit() else 30
        except:
            age2 = 30
            
        try:
            sugar2 = float(sugar) if sugar and sugar.replace('.', '').isdigit() else 90
        except:
            sugar2 = 90
            
        try:
            hemo2 = float(hemo) if hemo and hemo.replace('.', '').isdigit() else 14
        except:
            hemo2 = 14
            
        try:
            platelets2 = float(platelets) if platelets and platelets.replace('.', '').isdigit() else 250
        except:
            platelets2 = 250
            
        try:
            red_blood_cell2 = float(rbc) if rbc and rbc.replace('.', '').isdigit() else 5
        except:
            red_blood_cell2 = 5
        
        # Mock URLs for videos
        selected_urls = {
            'exercise_old': 'https://www.youtube.com/embed/DRomQhvuFWA',
            'exercise_young': 'https://www.youtube.com/embed/fd5-8Y_Uo1k',
            'sugar': 'https://www.youtube.com/embed/fd5-8Y_Uo1k',
            'hemo': 'https://www.youtube.com/embed/lSUc4h2vZE4',
            'platelets': 'https://www.youtube.com/embed/FfR0goXqIy0',
            'red_blood_cell': 'https://www.youtube.com/embed/lSUc4h2vZE4',
            'age': 'https://www.youtube.com/embed/DRomQhvuFWA',
            'weight': 'https://www.youtube.com/embed/fd5-8Y_Uo1k'
        }
        
        # Render the result template with the data
        return render_template('health_predictor/result.html',
                             class4=class4,
                             score_dt=score_dt,
                             disease=diseases,
                             class6=foods,
                             weight2=weight2,
                             age2=age2,
                             sugar2=sugar2,
                             hemo2=hemo2,
                             platelets2=platelets2,
                             red_blood_cell2=red_blood_cell2,
                             selected_urls=selected_urls)
    except Exception as e:
        # Log the error for debugging
        import logging
        logging.error(f"Error in health predictor: {str(e)}")
        # If there's an error, redirect back to the form with an error message
        return redirect('/health-predictor/predict-page')

@app.route('/health-predictor/register', methods=['GET', 'POST'])
def health_predictor_register():
    """Health Predictor register page"""
    # For now, just redirect back to login
    return redirect('/health-predictor/login')

@app.route('/api/predict', methods=['POST'])
def predict():
    """Enhanced prediction endpoint with comprehensive analysis"""
    try:
        if cv2 is None or np is None:
            return jsonify({'error': 'Image processing libraries not installed. Please install opencv-python and numpy.'}), 503
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload a valid image.'}), 400

        # Check if fruits_only mode is enabled (from webcam)
        fruits_only = request.form.get('fruits_only', '0') == '1'

        # Save the uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Process image with enhanced preprocessing for better detection
        ImageProcessor.resize_image(filepath, config.get('max_image_size', 800))
        ImageProcessor.enhance_image(filepath)
        
        # Additional preprocessing for webcam images
        img = cv2.imread(filepath)
        if img is not None:
            # Apply additional contrast enhancement
            lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
            l = clahe.apply(l)
            enhanced = cv2.merge([l, a, b])
            enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
            cv2.imwrite(filepath, enhanced)

        # Detect objects with CNN model and compute top-k suggestions
        detections = smart_model.detect_objects(filepath)
        top_k = smart_model.get_topk_generic_predictions(filepath, k=5)
        
        # Don't use fallback - if nothing passes strict filtering, return no detection
        if not detections:
            if fruits_only:
                return jsonify({
                    'success': False,
                    'error': 'No fruits or vegetables detected',
                    'message': 'Please point the camera at a fruit or vegetable. People, animals, and other objects are not detected.'
                }), 200  # Return 200 with success: false so frontend can handle it gracefully
            else:
                return jsonify({
                    'success': False,
                    'error': 'No objects detected in the image',
                    'message': 'No valid objects detected. Please ensure the image contains a fruit or vegetable.'
                }), 200

        # Get the best detection
        best_detection = max(detections, key=lambda x: x['confidence'])
        
        # Analyze ripeness
        ripeness_result = smart_model.analyze_ripeness(filepath, best_detection.get('bbox'))
        # Normalize ripeness to dict
        if isinstance(ripeness_result, str):
            ripeness_result = { 'ripeness': ripeness_result }
        
        # Assess quality
        quality_result = smart_model.assess_quality(filepath, best_detection.get('bbox'))
        # Normalize quality to dict with quality and score
        if isinstance(quality_result, (int, float)):
            score = float(quality_result)
            quality_result = {
                'score': score,
                'quality': 'Excellent' if score >= 0.8 else 'Good' if score >= 0.6 else 'Fair' if score >= 0.4 else 'Poor'
            }
        elif isinstance(quality_result, str):
            quality_result = { 'quality': quality_result, 'score': 0 }
        
        # Get comprehensive information
        item_name = best_detection['class_name']
        comprehensive_info = smart_model.get_comprehensive_info(item_name)
        
        # Get seasonal suggestions
        seasonal_info = smart_model.get_seasonal_suggestions(item_name)
        
        # Calculate edibility score with item name for enhanced analysis
        # Handle ripeness format for edibility calculation
        ripeness_for_edibility = ripeness_result
        if isinstance(ripeness_result, dict):
            ripeness_for_edibility = ripeness_result.get('ripeness', ripeness_result.get('level', 'Unknown'))
        
        edibility_score = smart_model.calculate_edibility_score(
            ripeness_for_edibility, quality_result, best_detection['confidence'], item_name
        )
        
        # Get enhanced analysis data
        # Handle ripeness format - extract string value if it's a dict
        ripeness_level = ripeness_result
        if isinstance(ripeness_result, dict):
            ripeness_level = ripeness_result.get('ripeness', ripeness_result.get('level', 'Unknown'))
        
        detailed_ripeness = smart_model.get_detailed_ripeness_analysis(item_name, ripeness_level)
        detailed_quality = smart_model.get_detailed_quality_assessment(item_name, quality_result.get('score', 0.5))
        nutritional_breakdown = smart_model.get_nutritional_breakdown(item_name)
        health_benefits = smart_model.get_health_benefits(item_name)
        storage_tips = smart_model.get_storage_tips(item_name)
        preparation_tips = smart_model.get_preparation_tips(item_name)
        
        # Prepare comprehensive response data
        detection_data = {
            'name': item_name,
            'confidence': best_detection['confidence'],
            'bbox': best_detection.get('bbox', []),  # Add bounding box for frontend
            'image_path': filepath,
            'ripeness': {
                'level': ripeness_level,
                'analysis': detailed_ripeness,
                'confidence': 'N/A'  # Will be updated based on analysis
            },
            'quality': {
                'level': quality_result.get('quality', 'Unknown'),
                'score': float(quality_result.get('score', 0)),
                'score_percent': f"{float(quality_result.get('score', 0)) * 100:.1f}%",
                'assessment': detailed_quality,
                'defects': quality_result.get('defects', [])
            },
            'edibility_score': edibility_score,
            'top_k': top_k,
            'nutrition_info': nutritional_breakdown,
            'health_benefits': health_benefits,
            'health_alerts': comprehensive_info.get('health_alerts', []),
            'cooking_advice': comprehensive_info.get('cooking_advice', ''),
            'seasonal_info': seasonal_info,
            'cultural_uses': comprehensive_info.get('cultural_uses', []),
            'allergies': comprehensive_info.get('allergies', []),
            'medical_conditions': comprehensive_info.get('medical_conditions', {}),
            'storage_tips': storage_tips,
            'preparation_tips': preparation_tips,
            'scientific_name': comprehensive_info.get('scientific_name', 'Unknown'),
            'category': comprehensive_info.get('category', 'Fruit/Vegetable'),
            'origin': comprehensive_info.get('origin', 'Unknown'),
            'timestamp': datetime.now().isoformat()
        }
        
        # Save to database
        try:
            save_result = db_manager.save_detection(detection_data)
            if save_result:
                logger.info(f"Detection saved successfully to database: {item_name}")
            else:
                logger.error(f"CRITICAL: Failed to save detection to database: {item_name}. Check database permissions and logs.")
        except Exception as save_error:
            logger.error(f"Exception while saving detection: {save_error}", exc_info=True)
        
        # Voice announcement
        if config.get('voice_enabled', True):
            voice_assistant.announce_detection(detection_data)
        
        return jsonify({
            'success': True,
            'detection': detection_data,
            'message': f'Successfully detected {item_name}'
        })

    except Exception as e:
        logger.error(f"Error in prediction: {str(e)}")
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/api/webcam_feed')
def webcam_feed():
    """Webcam feed for real-time detection - fruits and vegetables only"""
    def generate_frames():
        if cv2 is None:
            raise RuntimeError('OpenCV is not installed')
        cap = cv2.VideoCapture(0)
        frame_count = 0
        last_detection_time = 0
        detection_cooldown = 5  # Process every 5 frames (about 0.17 second at 30fps) for better responsiveness
        
        while True:
            success, frame = cap.read()
            if not success:
                break
            
            frame_count += 1
            current_time = time.time()
            
            # Process frame for detection (with cooldown for performance)
            detections = []
            if frame_count % detection_cooldown == 0 or (current_time - last_detection_time) > 0.3:
                try:
                    # Save frame temporarily
                    temp_path = os.path.join(app.config['UPLOAD_FOLDER'], 'temp_frame.jpg')
                    cv2.imwrite(temp_path, frame)
                    
                    # Detect objects with optimized confidence threshold for webcam
                    detections = smart_model.detect_objects(temp_path)
                    
                    # Additional filtering for fruits and vegetables only
                    filtered_detections = []
                    for detection in detections:
                        # Check if it's a fruit or vegetable
                        if smart_model.is_fruit_or_vegetable(detection['class_name']):
                            # Apply appropriate confidence threshold for webcam - lowered for better detection
                            if detection['confidence'] >= 0.3:  # Lowered threshold for better webcam detection
                                filtered_detections.append(detection)
                    
                    detections = filtered_detections
                    last_detection_time = current_time
                    
                    # Clean up temp file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
                    
                except Exception as e:
                    logger.error(f"Error processing webcam frame: {e}")
                    detections = []
            
            # Draw detections on frame (only fruits and vegetables)
            for detection in detections:
                bbox = detection['bbox']
                x1, y1, x2, y2 = map(int, bbox)
                
                # Color code based on confidence
                confidence = detection['confidence']
                if confidence >= 0.8:
                    color = (0, 255, 0)  # Green for high confidence
                elif confidence >= 0.6:
                    color = (0, 255, 255)  # Yellow for medium confidence
                else:
                    color = (0, 165, 255)  # Orange for low confidence
                
                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                
                # Draw label with confidence
                label = f"{detection['class_name']} {confidence:.2f}"
                label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
                
                # Draw background for text
                cv2.rectangle(frame, (x1, y1-25), (x1 + label_size[0], y1), color, -1)
                cv2.putText(frame, label, (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            
            # Add status text
            status_text = "Fruit & Vegetable Detection Active"
            cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 1)
            
            # Add detection count or no detection message
            if detections:
                count_text = f"Detected: {len(detections)} fruit(s)/vegetable(s)"
                cv2.putText(frame, count_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                cv2.putText(frame, count_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            else:
                no_detection_text = "No fruit/vegetable detected"
                # Make the message more visible
                cv2.putText(frame, no_detection_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 3)
                cv2.putText(frame, no_detection_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Convert frame to JPEG
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        
        cap.release()
    
    return Response(generate_frames(), 
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/webcam_detect', methods=['POST'])
def webcam_detect():
    """Webcam detection endpoint for detailed analysis"""
    try:
        # Ensure OpenCV is available
        if cv2 is None:
            return jsonify({'error': 'OpenCV not installed on server'}), 503
        # Get the image data from the request
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400

        # Save the uploaded file
        filename = secure_filename(file.filename or 'webcam_image.jpg')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Process image with timeout (Windows-compatible approach)
        import threading
        import time
        
        # Create a flag to indicate if processing is complete
        processing_complete = threading.Event()
        
        def run_with_timeout():
            try:
                # Process image
                max_size = config.get('max_image_size')
                if max_size is None:
                    max_size = 800
                ImageProcessor.resize_image(filepath, max_size)
                ImageProcessor.enhance_image(filepath)
                
                # Signal that processing is complete
                processing_complete.set()
            except Exception as e:
                # Store exception for later raising
                nonlocal exception_occurred
                exception_occurred = e
                processing_complete.set()
        
        exception_occurred = None
        # Start processing in a separate thread
        processing_thread = threading.Thread(target=run_with_timeout)
        processing_thread.start()
        
        # Wait for completion or timeout (30 seconds)
        processing_complete.wait(timeout=30)
        
        # Check if processing completed or timed out
        if not processing_complete.is_set():
            raise TimeoutError("Image processing timed out")
        
        # Check if an exception occurred during processing
        if exception_occurred:
            raise exception_occurred
        
        # Continue with detection logic
        try:
            # Process image
            max_size = config.get('max_image_size')
            if max_size is None:
                max_size = 800
            ImageProcessor.resize_image(filepath, max_size)
            ImageProcessor.enhance_image(filepath)
            
            # Check if we should use Gemini API for detection
            use_gemini = request.form.get('use_gemini', '0') == '1'
            
            if use_gemini:
                # Use Gemini API for detection
                detection_data = smart_model.detect_objects_with_gemini(filepath)
                
                # Check if Gemini detection was successful
                if detection_data.get('item_name') == 'unknown' or 'error' in detection_data:
                    return jsonify({
                        'success': False,
                        'message': 'No fruits or vegetables detected by Gemini',
                        'detection': detection_data
                    })
                
                # Add additional fields to match the expected response format
                detection_data['image_path'] = filepath
                detection_data['timestamp'] = datetime.now().isoformat()
                detection_data['all_detections'] = [detection_data]
                
                # Save to database
                try:
                    save_result = db_manager.save_detection(detection_data)
                    if save_result:
                        logger.info(f"Gemini webcam detection saved successfully to database: {detection_data['name']}")
                    else:
                        logger.error(f"CRITICAL: Failed to save Gemini webcam detection to database: {detection_data['name']}. Check database permissions and logs.")
                except Exception as save_error:
                    logger.error(f"Exception while saving Gemini webcam detection: {save_error}", exc_info=True)
                
                # Voice announcement
                if config.get('voice_enabled', True):
                    voice_assistant.announce_detection(detection_data)
                
                return jsonify({
                    'success': True,
                    'detection': detection_data,
                    'message': f'Detected {detection_data["name"]} with {detection_data["confidence"]:.1%} confidence using Gemini'
                })
            else:
                # Use existing CNN model for detection
                detections = smart_model.detect_objects(filepath)
                
                # Filter only fruits and vegetables
                filtered_detections = []
                for detection in detections:
                    if smart_model.is_fruit_or_vegetable(detection['class_name']):
                        if detection['confidence'] >= 0.3:  # Slightly lowered threshold for better detection
                            filtered_detections.append(detection)
            
                if not filtered_detections:
                    # Provide more detailed feedback about why detection failed
                    error_message = "No fruits or vegetables detected. "
                    if len(detections) > 0:
                        # Check if there were detections but they were filtered out
                        top_detection = max(detections, key=lambda x: x['confidence'])
                        if not smart_model.is_fruit_or_vegetable(top_detection['class_name']):
                            error_message += f"The system detected '{top_detection['class_name']}' but it's not recognized as a fruit or vegetable. "
                        elif top_detection['confidence'] < 0.3:
                            error_message += f"The system detected '{top_detection['class_name']}' but with low confidence ({top_detection['confidence']:.1%}). "
                            error_message += "Try adjusting the camera angle, lighting, or bringing the item closer. "
                        else:
                            error_message += "The detected items did not meet our confidence threshold. "
                    else:
                        error_message += "Ensure good lighting and hold the fruit or vegetable close to the camera. "
                        error_message += "Only fruits and vegetables are recognized by this system. "
                    
                    return jsonify({
                        'success': False,
                        'message': error_message.strip(),
                        'detections': []
                    })
                
                # Get the best detection
                best_detection = max(filtered_detections, key=lambda x: x['confidence'])
                item_name = best_detection['class_name']
                
                # Get comprehensive information
                comprehensive_info = smart_model.get_comprehensive_info(item_name)
                
                # Analyze ripeness
                ripeness_result = smart_model.analyze_ripeness(filepath, best_detection.get('bbox'))
                # Normalize ripeness to dict
                if isinstance(ripeness_result, str):
                    ripeness_result = { 'ripeness': ripeness_result }
                
                # Assess quality
                quality_result = smart_model.assess_quality(filepath, best_detection.get('bbox'))
                # Normalize quality to dict with quality and score
                if isinstance(quality_result, (int, float)):
                    score = float(quality_result)
                    quality_result = {
                        'score': score,
                        'quality': 'Excellent' if score >= 0.8 else 'Good' if score >= 0.6 else 'Fair' if score >= 0.4 else 'Poor'
                    }
                elif isinstance(quality_result, str):
                    quality_result = { 'quality': quality_result, 'score': 0 }
                
                # Get comprehensive information
                comprehensive_info = smart_model.get_comprehensive_info(item_name)
                
                # Get seasonal suggestions
                seasonal_info = smart_model.get_seasonal_suggestions(item_name)
                
                # Calculate edibility score with item name for enhanced analysis
                # Handle ripeness format for edibility calculation
                ripeness_for_edibility = ripeness_result
                if isinstance(ripeness_result, dict):
                    ripeness_for_edibility = ripeness_result.get('ripeness', ripeness_result.get('level', 'Unknown'))
                
                edibility_score = smart_model.calculate_edibility_score(
                    ripeness_for_edibility, quality_result, best_detection['confidence'], item_name
                )
                
                # Get enhanced analysis data
                # Handle ripeness format - extract string value if it's a dict
                ripeness_level = ripeness_result
                if isinstance(ripeness_result, dict):
                    ripeness_level = ripeness_result.get('ripeness', ripeness_result.get('level', 'Unknown'))
                
                detailed_ripeness = smart_model.get_detailed_ripeness_analysis(item_name, ripeness_level)
                detailed_quality = smart_model.get_detailed_quality_assessment(item_name, quality_result.get('score', 0.5))
                nutritional_breakdown = smart_model.get_nutritional_breakdown(item_name)
                health_benefits = smart_model.get_health_benefits(item_name)
                storage_tips = smart_model.get_storage_tips(item_name)
                preparation_tips = smart_model.get_preparation_tips(item_name)
                
                # Prepare comprehensive response data
                detection_data = {
                    'name': item_name,
                    'confidence': best_detection['confidence'],
                    'image_path': filepath,
                    'ripeness': {
                        'level': ripeness_level,
                        'analysis': detailed_ripeness,
                        'confidence': 'N/A'  # Will be updated based on analysis
                    },
                    'quality': {
                        'level': quality_result.get('quality', 'Unknown'),
                        'score': float(quality_result.get('score', 0)),
                        'score_percent': f"{float(quality_result.get('score', 0)) * 100:.1f}%",
                        'assessment': detailed_quality,
                        'defects': quality_result.get('defects', [])
                    },
                    'edibility_score': edibility_score,
                    'top_k': smart_model.get_topk_generic_predictions(filepath, k=5),
                    'nutrition_info': nutritional_breakdown,
                    'health_benefits': health_benefits,
                    'health_alerts': comprehensive_info.get('health_alerts', []),
                    'cooking_advice': comprehensive_info.get('cooking_advice', ''),
                    'seasonal_info': seasonal_info,
                    'cultural_uses': comprehensive_info.get('cultural_uses', []),
                    'allergies': comprehensive_info.get('allergies', []),
                    'medical_conditions': comprehensive_info.get('medical_conditions', {}),
                    'storage_tips': storage_tips,
                    'preparation_tips': preparation_tips,
                    'scientific_name': comprehensive_info.get('scientific_name', 'Unknown'),
                    'category': comprehensive_info.get('category', 'Fruit/Vegetable'),
                    'origin': comprehensive_info.get('origin', 'Unknown'),
                    'timestamp': datetime.now().isoformat(),
                    'all_detections': filtered_detections
                }
                
                # Save to database
                try:
                    save_result = db_manager.save_detection(detection_data)
                    if save_result:
                        logger.info(f"Webcam detection saved successfully to database: {item_name}")
                    else:
                        logger.error(f"CRITICAL: Failed to save webcam detection to database: {item_name}. Check database permissions and logs.")
                except Exception as save_error:
                    logger.error(f"Exception while saving webcam detection: {save_error}", exc_info=True)
                
                # Voice announcement
                if config.get('voice_enabled', True):
                    voice_assistant.announce_detection(detection_data)
                
                return jsonify({
                    'success': True,
                    'detection': detection_data,
                    'message': f'Detected {item_name} with {best_detection["confidence"]:.1%} confidence'
                })
        
        except TimeoutError:
            logger.error("Image processing timed out")
            return jsonify({'error': 'Processing timed out. Please try again with a different image.'}), 500
        except Exception as e:
            logger.error(f"Error in webcam detection: {str(e)}")
            return jsonify({'error': f'Error processing image: {str(e)}'}), 500
            
    except Exception as e:
        logger.error(f"Error in webcam detection: {str(e)}")
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/api/gemini_webcam_detect', methods=['POST'])
def gemini_webcam_detect():
    """Webcam detection endpoint using Gemini API for detailed analysis"""
    try:
        # Ensure OpenCV is available
        if cv2 is None:
            return jsonify({'error': 'OpenCV not installed on server'}), 503
        # Get the image data from the request
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400

        # Save the uploaded file
        filename = secure_filename(file.filename or 'webcam_image.jpg')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Process image
        max_size = config.get('max_image_size')
        if max_size is None:
            max_size = 800
        ImageProcessor.resize_image(filepath, max_size)
        ImageProcessor.enhance_image(filepath)
        
        # Use Gemini API for detection
        detection_data = smart_model.detect_objects_with_gemini(filepath)
        
        # Check if Gemini detection was successful
        if detection_data.get('item_name') == 'unknown' or 'error' in detection_data:
            return jsonify({
                'success': False,
                'message': 'The detected object is not a fruit or vegetable. Only fruits and vegetables are recognized by this system.',
                'detection': detection_data
            }), 200
        
        # Verify that the detected item is a fruit or vegetable
        item_name = detection_data.get('name', 'Unknown')
        if not smart_model.is_fruit_or_vegetable(item_name.lower()):
            return jsonify({
                'success': False,
                'message': f'The detected object "{item_name}" is not a fruit or vegetable. Only fruits and vegetables are recognized by this system.',
                'detection': detection_data
            }), 200
        
        # Add additional fields to match the expected response format
        detection_data['image_path'] = filepath
        detection_data['timestamp'] = datetime.now().isoformat()
        # Format as a list of detections to match the expected structure
        detection_data['all_detections'] = [{
            'class_name': detection_data.get('name', 'Unknown'),
            'confidence': detection_data.get('confidence', 0.0),
            'bbox': detection_data.get('bbox', [0, 0, 64, 64])
        }]
        
        # Save to database
        try:
            save_result = db_manager.save_detection(detection_data)
            if save_result:
                logger.info(f"Gemini webcam detection saved successfully to database: {detection_data['name']}")
            else:
                logger.error(f"CRITICAL: Failed to save Gemini webcam detection to database: {detection_data['name']}. Check database permissions and logs.")
        except Exception as save_error:
            logger.error(f"Exception while saving Gemini webcam detection: {save_error}", exc_info=True)
        
        # Voice announcement
        if config.get('voice_enabled', True):
            voice_assistant.announce_detection(detection_data)
        
        return jsonify({
            'success': True,
            'detection': detection_data,
            'message': f'Detected {detection_data["name"]} with {detection_data["confidence"]:.1%} confidence using Gemini'
        })

    except Exception as e:
        logger.error(f"Error in Gemini webcam detection: {str(e)}")
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/api/history')
def get_history():
    """Get detection history"""
    try:
        # Optional limit query parameter, default None means "all items"
        limit_param = request.args.get('limit', default=None, type=int)
        history = db_manager.get_detection_history(limit=limit_param)
        return jsonify({'success': True, 'history': history})
    except Exception as e:
        logger.error(f"Error getting history: {e}")
        return jsonify({'error': 'Failed to retrieve history'}), 500

@app.route('/api/history/delete', methods=['POST'])
def delete_history_item():
    """Delete a specific detection from history"""
    try:
        data = request.get_json() or {}
        name = data.get('name')
        timestamp = data.get('timestamp')
        
        if not name or not timestamp:
            return jsonify({'error': 'Name and timestamp are required'}), 400
        
        success = db_manager.delete_detection(name, timestamp)
        if success:
            return jsonify({'success': True, 'message': 'Detection deleted successfully'})
        else:
            return jsonify({'error': 'Failed to delete detection'}), 500
    except Exception as e:
        logger.error(f"Error deleting history item: {e}")
        return jsonify({'error': 'Failed to delete detection'}), 500

@app.route('/api/history/clear', methods=['POST'])
def clear_history():
    """Clear all detection history"""
    try:
        success = db_manager.clear_history()
        if success:
            return jsonify({'success': True, 'message': 'History cleared successfully'})
        else:
            return jsonify({'error': 'Failed to clear history'}), 500
    except Exception as e:
        logger.error(f"Error clearing history: {e}")
        return jsonify({'error': 'Failed to clear history'}), 500

@app.route('/api/analytics')
def get_analytics():
    """Get detection analytics"""
    try:
        analytics = db_manager.get_analytics()
        return jsonify({'success': True, 'analytics': analytics})
    except Exception as e:
        logger.error(f"Error getting analytics: {e}")
        return jsonify({'error': 'Failed to retrieve analytics'}), 500

@app.route('/api/voice/toggle', methods=['POST'])
def toggle_voice():
    """Toggle voice assistance"""
    try:
        enabled = voice_assistant.toggle_voice()
        config.set('voice_enabled', enabled)
        return jsonify({'success': True, 'voice_enabled': enabled})
    except Exception as e:
        logger.error(f"Error toggling voice: {e}")
        return jsonify({'error': 'Failed to toggle voice'}), 500

@app.route('/api/voice/speak', methods=['POST'])
def speak_text():
    """Speak custom text"""
    try:
        data = request.get_json() or {}
        text = data.get('text', '')
        lang = data.get('lang', 'en')
        
        if text:
            voice_assistant.speak_text(text, lang)
            return jsonify({'success': True, 'message': 'Text spoken successfully'})
        else:
            return jsonify({'error': 'No text provided'}), 400
    except Exception as e:
        logger.error(f"Error speaking text: {e}")
        return jsonify({'error': 'Failed to speak text'}), 500

@app.route('/api/settings', methods=['GET', 'POST'])
def settings_api():
    """Get or update settings"""
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'settings': {
                'voice_enabled': config.get('voice_enabled', True),
                'use_mongodb': config.get('use_mongodb', False),
                'max_image_size': config.get('max_image_size', 800),
                'detection_confidence_threshold': config.get('detection_confidence_threshold', 0.5),
                'quality_threshold': config.get('quality_threshold', 0.6)
            }
        })
    else:
        try:
            data = request.get_json() or {}
            for key, value in data.items():
                # Keep voice assistant runtime state in sync
                if key == 'voice_enabled':
                    try:
                        voice_assistant.enabled = bool(value)
                    except Exception:
                        pass
                config.set(key, value)
            return jsonify({'success': True, 'message': 'Settings updated successfully'})
        except Exception as e:
            logger.error(f"Error updating settings: {e}")
            return jsonify({'error': 'Failed to update settings'}), 500

@app.route('/api/items')
def get_items():
    """Get unique items from detection history"""
    try:
        history = db_manager.get_detection_history(limit=1000)
        items = list(set([item['name'] for item in history]))
        return jsonify({'success': True, 'items': items})
    except Exception as e:
        logger.error(f"Error getting items: {e}")
        return jsonify({'error': 'Failed to retrieve items'}), 500

@app.route('/api/items/<item_name>')
def get_item_details(item_name):
    """Get detailed information about a specific item"""
    try:
        # Get comprehensive info
        comprehensive_info = smart_model.get_comprehensive_info(item_name)
        
        # Get detection statistics
        history = db_manager.get_detection_history(limit=1000)
        item_detections = [item for item in history if item['name'].lower() == item_name.lower()]
        
        if item_detections:
            avg_confidence = sum(item['confidence'] for item in item_detections) / len(item_detections)
            avg_quality = sum(item.get('quality_score', 0) for item in item_detections) / len(item_detections)
            detection_count = len(item_detections)
        else:
            avg_confidence = 0
            avg_quality = 0
            detection_count = 0
        
        return jsonify({
            'success': True,
            'item': {
                'name': item_name,
                'comprehensive_info': comprehensive_info,
                'statistics': {
                    'detection_count': detection_count,
                    'average_confidence': round(avg_confidence, 2),
                    'average_quality_score': round(avg_quality, 2)
                }
            }
        })
    except Exception as e:
        logger.error(f"Error getting item details: {e}")
        return jsonify({'error': 'Failed to retrieve item details'}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    from flask import send_from_directory
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/model_info')
def model_info():
    """Get information about the loaded model for debugging"""
    try:
        info = smart_model.get_model_info()
        return jsonify({
            'success': True,
            'model_info': info
        })
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'error': 'Page not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    logger.info("Starting Smart Identification and Edibility Detection System...")
    logger.info(f"Voice assistance: {'Enabled' if config.get('voice_enabled', True) else 'Disabled'}")
    logger.info(f"MongoDB: {'Enabled' if config.get('use_mongodb', False) else 'Disabled (using SQLite)'}")

    # Optional HTTPS support
    ssl_context = None
    use_https = bool(config.get('use_https', False) or os.environ.get('USE_HTTPS', '').lower() in {'1', 'true', 'yes'})
    if use_https:
        cert_path = config.get('https_cert', '')
        if cert_path:
            cert_path = cert_path.strip()
        key_path = config.get('https_key', '')
        if key_path:
            key_path = key_path.strip()
        if cert_path and key_path and os.path.exists(cert_path) and os.path.exists(key_path):
            ssl_context = (cert_path, key_path)
            logger.info(f"HTTPS enabled using certificate: {cert_path}")
        else:
            # Use adhoc only if cryptography is available
            try:
                import cryptography  # type: ignore
                ssl_context = 'adhoc'
                logger.warning("HTTPS enabled with ad-hoc certificate. Browsers may show a security warning.")
            except Exception:
                ssl_context = None
                logger.error(
                    "HTTPS requested but 'cryptography' is not installed. Serving over HTTP. "
                    "Install it with: pip install cryptography, or provide https_cert/https_key."
                )
    else:
        logger.info("HTTPS disabled (serving over HTTP)")

    # Concise startup URL hint
    try:
        scheme = 'https' if ssl_context else 'http'
        lan_ip = socket.gethostbyname(socket.gethostname())
        logger.warning(f"Open in browser: {scheme}://localhost:5000  or  {scheme}://{lan_ip}:5000")
    except Exception:
        logger.warning("Open in browser: http(s)://localhost:5000")

    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True, ssl_context=ssl_context)

