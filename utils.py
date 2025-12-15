import os
import json
import sqlite3
from datetime import datetime
import logging
import tempfile
import threading
import time

logger = logging.getLogger(__name__)

# Try to import optional dependencies
try:
    from pymongo import MongoClient
    MONGODB_AVAILABLE = True
except ImportError:
    MONGODB_AVAILABLE = False
    logger.warning("MongoDB not available, using SQLite only")

try:
    from gtts import gTTS
    GTTs_AVAILABLE = True
except ImportError:
    GTTs_AVAILABLE = False
    logger.warning("gTTS not available, voice features disabled")

try:
    from playsound import playsound
    PLAYSOUND_AVAILABLE = True
except ImportError:
    PLAYSOUND_AVAILABLE = False
    logger.warning("playsound not available, audio playback disabled")

class DatabaseManager:
    def __init__(self, use_mongodb=False, db_path=None):
        """Initialize database manager"""
        self.use_mongodb = use_mongodb and MONGODB_AVAILABLE
        
        # Set database path (use absolute path to avoid issues)
        if db_path:
            self.db_path = db_path
        else:
            # Get the directory where this script is located
            script_dir = os.path.dirname(os.path.abspath(__file__))
            self.db_path = os.path.join(script_dir, 'detection_history.db')
        
        logger.info(f"Database path: {self.db_path}")
        
        if self.use_mongodb and MONGODB_AVAILABLE:
            try:
                # In production, use environment variables for connection string
                from pymongo import MongoClient
                self.mongo_client = MongoClient('mongodb://localhost:27017/')
                self.db = self.mongo_client['smart_detection']
                self.detections_collection = self.db['detections']
                logger.info("MongoDB connection established")
            except Exception as e:
                logger.error(f"MongoDB connection failed: {e}")
                self.use_mongodb = False
        
        # Always initialize SQLite as fallback
        self.init_sqlite_db()
    
    def init_sqlite_db(self):
        """Initialize SQLite database with enhanced schema"""
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            logger.info(f"Initializing SQLite database at: {self.db_path}")
        except Exception as e:
            logger.error(f"Failed to connect to database at {self.db_path}: {e}")
            raise
        
        # Enhanced detections table
        c.execute('''
            CREATE TABLE IF NOT EXISTS detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                confidence REAL NOT NULL,
                image_path TEXT NOT NULL,
                ripeness TEXT,
                quality_score REAL,
                edibility_score REAL,
                defects TEXT,
                nutrition_info TEXT,
                health_alerts TEXT,
                cooking_advice TEXT,
                seasonal_info TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Check if columns exist and add them if they don't
        try:
            c.execute("SELECT ripeness FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN ripeness TEXT")
        
        try:
            c.execute("SELECT quality_score FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN quality_score REAL")
        
        try:
            c.execute("SELECT edibility_score FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN edibility_score REAL")
        
        try:
            c.execute("SELECT defects FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN defects TEXT")
        
        try:
            c.execute("SELECT nutrition_info FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN nutrition_info TEXT")
        
        try:
            c.execute("SELECT health_alerts FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN health_alerts TEXT")
        
        try:
            c.execute("SELECT cooking_advice FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN cooking_advice TEXT")
        
        try:
            c.execute("SELECT seasonal_info FROM detections LIMIT 1")
        except sqlite3.OperationalError:
            c.execute("ALTER TABLE detections ADD COLUMN seasonal_info TEXT")
        
        # User preferences table
        c.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT UNIQUE,
                region TEXT,
                dietary_restrictions TEXT,
                medical_conditions TEXT,
                voice_enabled BOOLEAN DEFAULT 0,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Detection analytics table
        c.execute('''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT,
                detection_count INTEGER DEFAULT 1,
                avg_confidence REAL,
                avg_quality_score REAL,
                last_detected DATETIME,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_detection(self, detection_data):
        """Save detection data to database"""
        if self.use_mongodb:
            try:
                # Convert to MongoDB document
                doc = {
                    'name': detection_data['name'],
                    'confidence': detection_data['confidence'],
                    'image_path': detection_data['image_path'],
                    'ripeness': detection_data.get('ripeness', {}),
                    'quality': detection_data.get('quality', {}),
                    'edibility_score': detection_data.get('edibility_score', 0),
                    'nutrition_info': detection_data.get('nutrition_info', {}),
                    'health_alerts': detection_data.get('health_alerts', []),
                    'cooking_advice': detection_data.get('cooking_advice', ''),
                    'seasonal_info': detection_data.get('seasonal_info', {}),
                    'timestamp': datetime.now()
                }
                self.detections_collection.insert_one(doc)
                return True
            except Exception as e:
                logger.error(f"MongoDB save failed: {e}")
                self.use_mongodb = False
        
        # SQLite fallback
        try:
            # Get just the filename from the path for storage
            image_path = detection_data.get('image_path', '')
            if image_path:
                # Extract just the filename if it's a full path
                if os.path.sep in image_path or '/' in image_path:
                    image_path = os.path.basename(image_path)
            
            # Ensure database exists and is initialized
            if not os.path.exists(self.db_path):
                logger.warning(f"Database file not found at {self.db_path}, initializing...")
                self.init_sqlite_db()
            
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            
            # Ensure table exists
            c.execute('''
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='detections'
            ''')
            if not c.fetchone():
                logger.warning("Detections table does not exist. Creating...")
                self.init_sqlite_db()
                conn = sqlite3.connect(self.db_path)
                c = conn.cursor()
            
            # Extract ripeness value
            ripeness_value = detection_data.get('ripeness', 'Unknown')
            if isinstance(ripeness_value, dict):
                ripeness_str = ripeness_value.get('level') or ripeness_value.get('ripeness') or 'Unknown'
            elif isinstance(ripeness_value, str):
                ripeness_str = ripeness_value
            else:
                ripeness_str = 'Unknown'
            
            # Extract quality score
            quality_data = detection_data.get('quality', {})
            if isinstance(quality_data, dict):
                quality_score = float(quality_data.get('score', 0))
            else:
                quality_score = 0.0
            
            # Extract edibility score
            edibility_score = detection_data.get('edibility_score', 0)
            if isinstance(edibility_score, dict):
                # Handle if it's a dict with 'score' key
                score_value = edibility_score.get('score', 0)
                if isinstance(score_value, str):
                    # Remove '%' and convert to float (e.g., "78.5%" -> 0.785)
                    score_value = score_value.replace('%', '').strip()
                    edibility_score = float(score_value) / 100.0 if score_value else 0.0
                else:
                    edibility_score = float(score_value) if score_value else 0.0
            elif isinstance(edibility_score, str):
                # Handle if it's a string percentage (e.g., "78.5%")
                edibility_score = edibility_score.replace('%', '').strip()
                edibility_score = float(edibility_score) / 100.0 if edibility_score else 0.0
            else:
                edibility_score = float(edibility_score) if edibility_score else 0.0
            
            # Validate required fields
            item_name = detection_data.get('name', 'Unknown')
            if not item_name or item_name == 'Unknown':
                logger.warning("Attempting to save detection with invalid name")
            
            confidence = float(detection_data.get('confidence', 0))
            if confidence <= 0:
                logger.warning(f"Low confidence value: {confidence}")
            
            # Prepare data for insertion
            insert_data = (
                item_name,
                confidence,
                image_path or 'unknown.jpg',
                ripeness_str,
                quality_score,
                edibility_score,
                json.dumps(quality_data.get('defects', []) if isinstance(quality_data, dict) else []),
                json.dumps(detection_data.get('nutrition_info', {})),
                json.dumps(detection_data.get('health_alerts', [])),
                detection_data.get('cooking_advice', ''),
                json.dumps(detection_data.get('seasonal_info', {})),
                datetime.now().isoformat()
            )
            
            logger.debug(f"Inserting detection: name={item_name}, confidence={confidence}, image={image_path}")
            
            c.execute('''
                INSERT INTO detections (
                    name, confidence, image_path, ripeness, quality_score,
                    edibility_score, defects, nutrition_info, health_alerts,
                    cooking_advice, seasonal_info, timestamp
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', insert_data)
            
            conn.commit()
            detection_id = c.lastrowid
            
            # Verify the insert worked
            c.execute('SELECT COUNT(*) FROM detections WHERE id = ?', (detection_id,))
            count = c.fetchone()[0]
            
            conn.close()
            
            if count > 0:
                logger.info(f"Successfully saved detection: {item_name} (ID: {detection_id}, Confidence: {confidence:.2%})")
                return True
            else:
                logger.error(f"Failed to verify saved detection: {item_name} (ID: {detection_id})")
                return False
        except Exception as e:
            logger.error(f"SQLite save failed: {e}", exc_info=True)
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            return False
    
    def get_detection_history(self, limit=None):
        """Get recent detection history"""
        if self.use_mongodb:
            try:
                cursor = self.detections_collection.find().sort('timestamp', -1)
                if limit and limit > 0:
                    cursor = cursor.limit(limit)
                return list(cursor)
            except Exception as e:
                logger.error(f"MongoDB query failed: {e}")
                self.use_mongodb = False
        
        # SQLite fallback
        try:
            # Ensure database exists
            if not os.path.exists(self.db_path):
                logger.warning(f"Database file not found at {self.db_path}, initializing...")
                self.init_sqlite_db()
            
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            
            # Check if table exists
            c.execute('''
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name='detections'
            ''')
            if not c.fetchone():
                logger.warning("Detections table does not exist. Initializing database...")
                self.init_sqlite_db()
                conn = sqlite3.connect(self.db_path)
                c = conn.cursor()
            
            base_query = '''
                SELECT name, confidence, image_path, ripeness, quality_score,
                       edibility_score, defects, nutrition_info, health_alerts,
                       cooking_advice, seasonal_info, timestamp
                FROM detections 
                ORDER BY timestamp DESC 
            '''
            params: tuple = ()
            if limit and limit > 0:
                base_query += 'LIMIT ?'
                params = (limit,)
            
            c.execute(base_query, params)
            
            results = []
            for row in c.fetchall():
                try:
                    # Parse ripeness data
                    ripeness_data = row[3] if row[3] else 'Unknown'
                    if isinstance(ripeness_data, str):
                        ripeness = {'ripeness': ripeness_data, 'level': ripeness_data}
                    else:
                        ripeness = {'ripeness': str(ripeness_data), 'level': str(ripeness_data)}
                    
                    # Parse quality data
                    quality_score = float(row[4]) if row[4] else 0.0
                    defects_str = row[6] if row[6] else '[]'
                    try:
                        defects = json.loads(defects_str) if defects_str else []
                    except:
                        defects = []
                    
                    quality = {
                        'score': quality_score,
                        'quality': 'Excellent' if quality_score >= 0.8 else 'Good' if quality_score >= 0.6 else 'Fair' if quality_score >= 0.4 else 'Poor',
                        'defects': defects
                    }
                    
                    # Parse nutrition info
                    nutrition_str = row[7] if row[7] else '{}'
                    try:
                        nutrition_info = json.loads(nutrition_str) if nutrition_str else {}
                    except:
                        nutrition_info = {}
                    
                    # Parse health alerts
                    alerts_str = row[8] if row[8] else '[]'
                    try:
                        health_alerts = json.loads(alerts_str) if alerts_str else []
                    except:
                        health_alerts = []
                    
                    # Parse seasonal info
                    seasonal_str = row[10] if row[10] else '{}'
                    try:
                        seasonal_info = json.loads(seasonal_str) if seasonal_str else {}
                    except:
                        seasonal_info = {}
                    
                    # Normalize image path for web (handle Windows backslashes)
                    raw_image_path = row[2] or ''
                    normalized_image_path = raw_image_path.replace('\\', '/')
                    image_filename = normalized_image_path.split('/')[-1] if normalized_image_path else ''

                    results.append({
                        'name': row[0] or 'Unknown',
                        'confidence': float(row[1]) if row[1] else 0.0,
                        'image_path': normalized_image_path,
                        'image_filename': image_filename,
                        'ripeness': ripeness,
                        'quality': quality,
                        'edibility_score': float(row[5]) if row[5] else 0.0,
                        'defects': defects,
                        'nutrition_info': nutrition_info,
                        'health_alerts': health_alerts,
                        'cooking_advice': row[9] or '',
                        'seasonal_info': seasonal_info,
                        'timestamp': (row[11] or datetime.now().isoformat())
                    })
                except Exception as row_error:
                    logger.error(f"Error parsing history row: {row_error}")
                    continue
            
            conn.close()
            logger.info(f"Retrieved {len(results)} detection records from history")
            return results
        except Exception as e:
            logger.error(f"SQLite query failed: {e}", exc_info=True)
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            return []
    
    def delete_detection(self, name, timestamp):
        """Delete a specific detection from history"""
        if self.use_mongodb:
            try:
                result = self.detections_collection.delete_one({
                    'name': name,
                    'timestamp': timestamp
                })
                return result.deleted_count > 0
            except Exception as e:
                logger.error(f"MongoDB delete failed: {e}")
                self.use_mongodb = False
        
        # SQLite fallback
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            
            # Delete the specific detection
            c.execute('''
                DELETE FROM detections 
                WHERE name = ? AND timestamp = ?
            ''', (name, timestamp))
            
            conn.commit()
            deleted_count = c.rowcount
            conn.close()
            
            return deleted_count > 0
        except Exception as e:
            logger.error(f"SQLite delete failed: {e}")
            return False
    
    def clear_history(self):
        """Clear all detection history"""
        if self.use_mongodb:
            try:
                result = self.detections_collection.delete_many({})
                return True
            except Exception as e:
                logger.error(f"MongoDB clear failed: {e}")
                self.use_mongodb = False
        
        # SQLite fallback
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            
            # Clear all detections
            c.execute('DELETE FROM detections')
            
            conn.commit()
            conn.close()
            
            return True
        except Exception as e:
            logger.error(f"SQLite clear failed: {e}")
            return False
    
    def get_analytics(self):
        """Get detection analytics"""
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            
            # Get item statistics
            c.execute('''
                SELECT name, COUNT(*) as count, AVG(confidence) as avg_conf,
                       AVG(quality_score) as avg_quality, MAX(timestamp) as last_detected
                FROM detections 
                GROUP BY name 
                ORDER BY count DESC
            ''')
            
            analytics = []
            for row in c.fetchall():
                analytics.append({
                    'item_name': row[0],
                    'detection_count': row[1],
                    'avg_confidence': round(row[2], 2) if row[2] else 0,
                    'avg_quality_score': round(row[3], 2) if row[3] else 0,
                    'last_detected': row[4]
                })
            
            conn.close()
            return analytics
        except Exception as e:
            logger.error(f"Analytics query failed: {e}")
            return []

class VoiceAssistant:
    def __init__(self):
        """Initialize voice assistant"""
        self.enabled = GTTs_AVAILABLE and PLAYSOUND_AVAILABLE
        self.temp_dir = tempfile.mkdtemp()
        self._last_announced_item = None
        self._last_announced_time = 0.0
        if not self.enabled:
            logger.warning("Voice assistant disabled due to missing dependencies")
    
    def speak_text(self, text, lang='en'):
        """Convert text to speech and play it"""
        if not self.enabled or not GTTs_AVAILABLE:
            return
        
        try:
            # Create temporary file for audio
            temp_file = os.path.join(self.temp_dir, f"speech_{int(time.time())}.mp3")
            
            # Convert text to speech
            if GTTs_AVAILABLE:
                from gtts import gTTS
                tts = gTTS(text=text, lang=lang, slow=False)
                tts.save(temp_file)
            
            # Play audio in background thread
            def play_audio():
                try:
                    if PLAYSOUND_AVAILABLE:
                        from playsound import playsound
                        playsound(temp_file)
                    # Clean up temp file
                    os.remove(temp_file)
                except Exception as e:
                    logger.error(f"Audio playback failed: {e}")
            
            thread = threading.Thread(target=play_audio)
            thread.daemon = True
            thread.start()
            
        except Exception as e:
            logger.error(f"Text-to-speech failed: {e}")
    
    def announce_detection(self, detection_result):
        """Announce detection results"""
        if not self.enabled:
            return

        item_name = detection_result.get('name', 'Unknown item')
        confidence = detection_result.get('confidence', 0)
        try:
            from time import time as _now
            config = ConfigManager()
            threshold = config.get('detection_confidence_threshold', 0.5)
            if threshold is None:
                threshold = 0.5
            threshold = float(threshold)
            cooldown_sec = 8.0
            now = _now()
            # Debounce: announce if item changes or cooldown elapsed and confidence is decent
            should_announce = (
                item_name != self._last_announced_item or (now - self._last_announced_time) >= cooldown_sec
            ) and (confidence >= max(0.55, threshold))
            if not should_announce:
                return
            self._last_announced_item = item_name
            self._last_announced_time = now
        except Exception:
            pass

        # Normalize ripeness which can be a string or dict with different keys
        ripeness_value = detection_result.get('ripeness')
        if isinstance(ripeness_value, dict):
            ripeness = ripeness_value.get('ripeness') or ripeness_value.get('level') or 'unknown'
        elif isinstance(ripeness_value, str):
            ripeness = ripeness_value
        else:
            ripeness = 'unknown'

        # Normalize quality which can be a string or dict with 'quality'/'score'
        quality_value = detection_result.get('quality')
        if isinstance(quality_value, dict):
            quality = quality_value.get('quality')
            if not quality and 'score' in quality_value:
                score = quality_value.get('score') or 0
                quality = 'Excellent' if score >= 0.8 else 'Good' if score >= 0.6 else 'Fair' if score >= 0.4 else 'Poor'
            quality = quality or 'unknown'
        elif isinstance(quality_value, str):
            quality = quality_value
        else:
            quality = 'unknown'

        text = f"Detected {item_name} with {confidence:.1%} confidence. "
        text += f"Ripeness: {ripeness}. Quality: {quality}."

        self.speak_text(text)
    
    def toggle_voice(self):
        """Toggle voice assistance on/off"""
        self.enabled = not self.enabled
        return self.enabled

class ImageProcessor:
    @staticmethod
    def resize_image(image_path, max_size=800):
        """Resize image while maintaining aspect ratio"""
        import cv2
        
        # Validate and normalize max_size
        try:
            if max_size is None:
                raise TypeError("max_size is None")
            max_size = int(max_size)
        except (TypeError, ValueError):
            logger.warning(f"Invalid max_size '{max_size}' provided to resize_image. Falling back to 800.")
            max_size = 800
        
        if max_size <= 0:
            logger.warning(f"Non-positive max_size '{max_size}' provided to resize_image. Falling back to 800.")
            max_size = 800
        
        img = cv2.imread(image_path)
        if img is None:
            return False
        
        height, width = img.shape[:2]
        
        if max(height, width) <= max_size:
            return True  # No resize needed
        
        # Calculate new dimensions
        if height > width:
            new_height = max_size
            new_width = int(width * max_size / height)
        else:
            new_width = max_size
            new_height = int(height * max_size / width)
        
        # Resize image with better interpolation for quality
        resized = cv2.resize(img, (new_width, new_height), interpolation=cv2.INTER_AREA)
        
        # Save resized image
        cv2.imwrite(image_path, resized)
        return True
    
    @staticmethod
    def enhance_image(image_path):
        """Enhance image for better detection with optimized techniques"""
        import cv2
        import numpy as np
        
        img = cv2.imread(image_path)
        if img is None:
            return False
        
        # Convert to LAB color space for better color enhancement
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        
        # Apply CLAHE to L channel with optimized parameters
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        lab[:,:,0] = clahe.apply(lab[:,:,0])
        
        # Convert back to BGR
        enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Save enhanced image
        cv2.imwrite(image_path, enhanced)
        return True

class ConfigManager:
    def __init__(self, config_file='config.json'):
        """Initialize configuration manager"""
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        default_config = {
            'voice_enabled': True,
            'use_mongodb': False,
            'max_image_size': 800,
            'detection_confidence_threshold': 0.5,
            'quality_threshold': 0.6,
            'use_https': False,
            'https_cert': '',
            'https_key': '',
            'supported_languages': ['en', 'es', 'fr'],
            'api_keys': {
                'nutrition_api': '',
                'weather_api': ''
            }
        }
        
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    # Merge with defaults
                    for key, value in default_config.items():
                        if key not in config:
                            config[key] = value
                    return config
            else:
                # Create default config file
                self.save_config(default_config)
                return default_config
        except Exception as e:
            logger.error(f"Config load failed: {e}")
            return default_config
    
    def save_config(self, config=None):
        """Save configuration to file"""
        if config is None:
            config = self.config
        
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            return True
        except Exception as e:
            logger.error(f"Config save failed: {e}")
            return False
    
    def get(self, key, default=None):
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """Set configuration value"""
        self.config[key] = value
        return self.save_config()
