import base64
import json
import logging
import os
from typing import Dict, Any, Optional

import google.generativeai as genai
from utils import ConfigManager

logger = logging.getLogger(__name__)

# System prompt for Gemini
SYSTEM_PROMPT = """You are a Food Image Analyzer.
Identify the fruit/vegetable/leafy green and return STRICT JSON:

{
"item_name": "",
"scientific_name": "",
"confidence": "",
"edible": "",
"ripeness_level": "",
"ripeness_confidence": "",
"quality_level": "",
"nutrition": {
"calories": "",
"carbs": "",
"fat": "",
"fiber": "",
"protein": "",
"minerals": {
"potassium": "",
"magnesium": "",
"iron": "",
"phosphorus": ""
},
"sugar": "",
"vitamins": {
"vitamin_b6": "",
"vitamin_c": "",
"vitamin_a": ""
}
},
"health_alerts": [],
"medical_considerations": {
"diabetes": "",
"digestive": "",
"heart": "",
"kidney": ""
},
"allergy_info": [],
"health_benefits": [],
"cooking_advice": [],
"storage_tips": [],
"preparation_tips": [],
"extra_notes": ""
}

If not a fruit or vegetable, respond with:
{ "item_name": "unknown" }"""

class GeminiFoodAnalyzer:
    def __init__(self):
        """Initialize the Gemini food analyzer"""
        self.config = ConfigManager()
        self.api_key = self.config.get('api_keys', {}).get('gemini_api', '')
        
        if not self.api_key:
            logger.warning("Gemini API key not found in config. Gemini integration will be disabled.")
            self.model = None
            return
            
        try:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro-vision')
            logger.info("Gemini model initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini model: {e}")
            self.model = None
    
    def encode_image_to_base64(self, image_path: str) -> str:
        """Encode image to base64 string"""
        try:
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')
        except Exception as e:
            logger.error(f"Failed to encode image: {e}")
            return ""
    
    def analyze_food_image(self, image_path: str) -> Dict[str, Any]:
        """Analyze food image using Gemini API"""
        if not self.model:
            return {"item_name": "unknown", "error": "Gemini model not initialized"}
        
        try:
            # Encode image to base64
            image_base64 = self.encode_image_to_base64(image_path)
            if not image_base64:
                return {"item_name": "unknown", "error": "Failed to encode image"}
            
            # Create the prompt
            prompt = f"{SYSTEM_PROMPT}\n\nAnalyze this food image and return the structured JSON response."
            
            # Generate content with Gemini
            response = self.model.generate_content([
                prompt,
                {"mime_type": "image/jpeg", "data": image_base64}
            ], generation_config={"temperature": 0.1})
            
            # Parse the response
            if response.text:
                # Try to parse as JSON
                try:
                    result = json.loads(response.text)
                    return result
                except json.JSONDecodeError:
                    # If not valid JSON, return as unknown
                    logger.warning(f"Gemini response is not valid JSON: {response.text}")
                    return {"item_name": "unknown", "raw_response": response.text}
            else:
                return {"item_name": "unknown", "error": "Empty response from Gemini"}
                
        except Exception as e:
            logger.error(f"Error analyzing food image with Gemini: {e}")
            return {"item_name": "unknown", "error": str(e)}
    
    def is_available(self) -> bool:
        """Check if Gemini integration is available"""
        return self.model is not None

# Global instance
gemini_analyzer = GeminiFoodAnalyzer()