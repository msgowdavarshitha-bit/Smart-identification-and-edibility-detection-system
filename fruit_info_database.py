"""
Comprehensive Fruit and Vegetable Information Database
Provides detailed information about fruits and vegetables including nutrition, health, cultural uses, etc.
"""

import json
from datetime import datetime
from typing import Dict, List, Any, Optional

class FruitVegetableInfoDatabase:
    """Comprehensive database of fruit and vegetable information"""
    
    def __init__(self):
        self.info_database = self._initialize_database()
    
    def _initialize_database(self) -> Dict[str, Dict[str, Any]]:
        """Initialize the comprehensive information database"""
        return {
            "rambutan": {
                "name": "Rambutan",
                "scientific_name": "Nephelium lappaceum",
                "category": "Tropical Fruit",
                "origin": "Southeast Asia",
                "nutrition": {
                    "calories": "68 per 100g",
                    "vitamins": "Vitamin C (20.9mg), Vitamin B3 (1.35mg), Vitamin B6 (0.02mg)",
                    "minerals": "Potassium (42mg), Calcium (22mg), Iron (0.35mg), Phosphorus (9mg)",
                    "fiber": "0.9g per 100g",
                    "protein": "0.65g per 100g",
                    "carbs": "16.5g per 100g",
                    "fat": "0.21g per 100g",
                    "sugar": "13.2g per 100g"
                },
                "health_benefits": [
                    "Rich in vitamin C for immune support",
                    "Contains antioxidants that fight free radicals",
                    "Good source of iron for blood health",
                    "Low in calories and fat",
                    "Contains copper for bone and brain health"
                ],
                "health_alerts": [
                    "Wash thoroughly before consumption",
                    "High sugar content - consume in moderation",
                    "May cause allergic reactions in sensitive individuals",
                    "Seeds are not edible and should be discarded"
                ],
                "cooking_advice": "Wash thoroughly before consumption. Peel the hairy skin to reveal the white flesh. Can be eaten raw or used in fruit salads, desserts, and beverages. Remove the seed before eating.",
                "cultural_uses": [
                    "Fresh consumption",
                    "Fruit salads",
                    "Desserts and ice cream",
                    "Juices and smoothies",
                    "Traditional medicine in Southeast Asia"
                ],
                "seasonal_info": {
                    "peak_season": "Summer to early autumn",
                    "availability": "Tropical regions year-round",
                    "storage": "Store at room temperature for 2-3 days, refrigerate for up to 1 week"
                },
                "ripeness_indicators": {
                    "ripe": "Bright red or yellow skin, firm flesh, sweet aroma",
                    "unripe": "Green skin, hard flesh, no aroma",
                    "overripe": "Dark spots, soft flesh, fermented smell"
                },
                "allergies": [
                    "Rare: Oral allergy syndrome",
                    "Cross-reactivity with other tropical fruits"
                ],
                "medical_conditions": {
                    "diabetes": "High sugar content - monitor blood glucose levels",
                    "digestive": "Good source of fiber for digestive health",
                    "immune": "Excellent source of vitamin C for immune support",
                    "heart": "Low sodium content supports heart health"
                },
                "storage_tips": [
                    "Store at room temperature for immediate consumption",
                    "Refrigerate in perforated bags for longer storage",
                    "Avoid storing with ethylene-producing fruits",
                    "Consume within 3-5 days of purchase"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Make a shallow cut around the middle of the fruit",
                    "Twist to separate the halves",
                    "Remove the seed before eating",
                    "Discard any discolored or mushy flesh"
                ]
            },
            "apple": {
                "name": "Apple",
                "scientific_name": "Malus domestica",
                "category": "Temperate Fruit",
                "origin": "Central Asia",
                "nutrition": {
                    "calories": "52 per 100g",
                    "vitamins": "Vitamin C (4.6mg), Vitamin K (2.2mcg), Vitamin B6 (0.041mg)",
                    "minerals": "Potassium (107mg), Calcium (6mg), Iron (0.12mg), Phosphorus (11mg)",
                    "fiber": "2.4g per 100g",
                    "protein": "0.26g per 100g",
                    "carbs": "14g per 100g",
                    "fat": "0.17g per 100g",
                    "sugar": "10.4g per 100g"
                },
                "health_benefits": [
                    "Rich in dietary fiber for digestive health",
                    "Contains antioxidants like quercetin",
                    "May help lower cholesterol levels",
                    "Good source of vitamin C for immune support",
                    "Low glycemic index for blood sugar control"
                ],
                "health_alerts": [
                    "May contain pesticide residues - wash thoroughly",
                    "High in natural sugars",
                    "Seeds contain cyanide compounds - avoid consuming",
                    "May cause allergic reactions in sensitive individuals"
                ],
                "cooking_advice": "Wash thoroughly before eating. Can be eaten raw, baked, juiced, or cooked. Remove seeds and core before cooking. Best when fresh and crisp.",
                "cultural_uses": [
                    "Apple pie and desserts",
                    "Apple cider and juice",
                    "Apple sauce and preserves",
                    "Fresh salads",
                    "Cooking and baking"
                ],
                "seasonal_info": {
                    "peak_season": "Autumn",
                    "availability": "Year-round in most regions",
                    "storage": "Store in cool, dry place for weeks, refrigerate for months"
                },
                "ripeness_indicators": {
                    "ripe": "Firm flesh, sweet aroma, bright color",
                    "unripe": "Hard flesh, no aroma, green color",
                    "overripe": "Soft flesh, fermented smell, brown spots"
                },
                "allergies": [
                    "Rare: Oral allergy syndrome",
                    "Cross-reactivity with birch pollen"
                ],
                "medical_conditions": {
                    "diabetes": "Moderate glycemic index, consume in moderation",
                    "digestive": "High fiber content aids digestion",
                    "heart": "May help reduce risk of heart disease",
                    "immune": "Good source of vitamin C"
                },
                "storage_tips": [
                    "Store in cool, dry place away from direct sunlight",
                    "Keep separate from ethylene-producing fruits",
                    "Check regularly for spoilage",
                    "Refrigerate for extended storage"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Remove stem and any damaged areas",
                    "Core before cooking or baking",
                    "Slice just before serving to prevent browning",
                    "Use lemon juice to prevent oxidation"
                ]
            },
            "banana": {
                "name": "Banana",
                "scientific_name": "Musa acuminata",
                "category": "Tropical Fruit",
                "origin": "Southeast Asia",
                "nutrition": {
                    "calories": "89 per 100g",
                    "vitamins": "Vitamin B6 (0.367mg), Vitamin C (8.7mg), Vitamin A (3mcg)",
                    "minerals": "Potassium (358mg), Magnesium (27mg), Iron (0.26mg), Phosphorus (22mg)",
                    "fiber": "2.6g per 100g",
                    "protein": "1.09g per 100g",
                    "carbs": "23g per 100g",
                    "fat": "0.33g per 100g",
                    "sugar": "12.2g per 100g"
                },
                "health_benefits": [
                    "Excellent source of potassium for heart health",
                    "Rich in vitamin B6 for brain function",
                    "Good source of prebiotics for gut health",
                    "Natural energy boost from carbohydrates",
                    "May help regulate blood pressure"
                ],
                "health_alerts": [
                    "High in potassium - consult doctor if on potassium-restricted diet",
                    "May cause bloating in some people",
                    "High sugar content - consume in moderation",
                    "Can cause constipation if consumed in excess"
                ],
                "cooking_advice": "Peel before eating. Can be eaten raw, blended in smoothies, baked, or fried. Best when slightly spotted with brown spots indicating ripeness.",
                "cultural_uses": [
                    "Banana bread and muffins",
                    "Smoothies and shakes",
                    "Banana chips and dried fruit",
                    "Desserts and ice cream",
                    "Cooking and baking"
                ],
                "seasonal_info": {
                    "peak_season": "Year-round in tropical regions",
                    "availability": "Year-round globally",
                    "storage": "Store at room temperature, refrigerate when ripe"
                },
                "ripeness_indicators": {
                    "ripe": "Yellow skin with brown spots, sweet aroma, soft flesh",
                    "unripe": "Green skin, hard flesh, no aroma",
                    "overripe": "Black skin, very soft flesh, strong sweet smell"
                },
                "allergies": [
                    "Rare: Latex-fruit syndrome",
                    "Cross-reactivity with other tropical fruits"
                ],
                "medical_conditions": {
                    "diabetes": "High glycemic index, monitor blood sugar",
                    "digestive": "Good for gut health, contains prebiotics",
                    "heart": "High potassium supports heart health",
                    "kidney": "High potassium - avoid if kidney problems"
                },
                "storage_tips": [
                    "Store at room temperature until ripe",
                    "Refrigerate when ripe to slow further ripening",
                    "Freeze overripe bananas for smoothies",
                    "Keep away from other fruits to prevent over-ripening"
                ],
                "preparation_tips": [
                    "Peel from the stem end",
                    "Remove any brown or damaged areas",
                    "Slice for salads or desserts",
                    "Mash for baking",
                    "Freeze for smoothies"
                ]
            },
            "tomato": {
                "name": "Tomato",
                "scientific_name": "Solanum lycopersicum",
                "category": "Vegetable (Botanically a Fruit)",
                "origin": "South America",
                "nutrition": {
                    "calories": "18 per 100g",
                    "vitamins": "Vitamin C (13.7mg), Vitamin K (7.9mcg), Vitamin A (833IU)",
                    "minerals": "Potassium (237mg), Calcium (10mg), Iron (0.27mg), Phosphorus (24mg)",
                    "fiber": "1.2g per 100g",
                    "protein": "0.88g per 100g",
                    "carbs": "3.9g per 100g",
                    "fat": "0.2g per 100g",
                    "sugar": "2.6g per 100g"
                },
                "health_benefits": [
                    "Rich in lycopene, a powerful antioxidant",
                    "Good source of vitamin C for immune support",
                    "May help reduce risk of heart disease",
                    "Contains folate for cell health",
                    "Low in calories and fat"
                ],
                "health_alerts": [
                    "May cause acid reflux in sensitive individuals",
                    "Contains solanine in green parts - avoid green tomatoes",
                    "May cause allergic reactions in some people",
                    "High in oxalates - avoid if kidney stones"
                ],
                "cooking_advice": "Wash thoroughly. Can be eaten raw, cooked, or processed. Remove green parts and stems. Cooking increases lycopene availability.",
                "cultural_uses": [
                    "Tomato sauce and pasta",
                    "Salads and sandwiches",
                    "Soups and stews",
                    "Pizza and Italian dishes",
                    "Salsas and condiments"
                ],
                "seasonal_info": {
                    "peak_season": "Summer",
                    "availability": "Year-round in most regions",
                    "storage": "Store at room temperature until ripe, then refrigerate"
                },
                "ripeness_indicators": {
                    "ripe": "Firm but slightly soft, bright red color, sweet aroma",
                    "unripe": "Hard flesh, green color, no aroma",
                    "overripe": "Very soft flesh, wrinkled skin, fermented smell"
                },
                "allergies": [
                    "Rare: Oral allergy syndrome",
                    "Cross-reactivity with other nightshades"
                ],
                "medical_conditions": {
                    "acid_reflux": "May aggravate symptoms",
                    "digestive": "Good source of lycopene for heart health",
                    "heart": "Lycopene may reduce heart disease risk",
                    "immune": "Good source of vitamin C"
                },
                "storage_tips": [
                    "Store at room temperature until ripe",
                    "Refrigerate ripe tomatoes for 2-3 days",
                    "Keep away from direct sunlight",
                    "Don't store in plastic bags"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Remove stem and any damaged areas",
                    "Core before cooking",
                    "Blanch to remove skin if needed",
                    "Use in salads, cooking, or canning"
                ]
            },
            "orange": {
                "name": "Orange",
                "scientific_name": "Citrus sinensis",
                "category": "Citrus Fruit",
                "origin": "Southeast Asia",
                "nutrition": {
                    "calories": "47 per 100g",
                    "vitamins": "Vitamin C (53.2mg), Vitamin A (225IU), Vitamin B6 (0.06mg)",
                    "minerals": "Potassium (181mg), Calcium (40mg), Iron (0.1mg), Phosphorus (14mg)",
                    "fiber": "2.4g per 100g",
                    "protein": "0.94g per 100g",
                    "carbs": "12g per 100g",
                    "fat": "0.12g per 100g",
                    "sugar": "9.4g per 100g"
                },
                "health_benefits": [
                    "Excellent source of vitamin C for immune support",
                    "Rich in antioxidants and flavonoids",
                    "Good source of fiber for digestive health",
                    "May help reduce risk of kidney stones",
                    "Contains folate for cell health"
                ],
                "health_alerts": [
                    "High in vitamin C - may cause stomach upset in excess",
                    "May cause heartburn in sensitive individuals",
                    "Acidic content may affect tooth enamel",
                    "May interact with certain medications"
                ],
                "cooking_advice": "Peel before eating. Can be eaten raw, juiced, or used in cooking. Remove seeds. Best when fresh and juicy.",
                "cultural_uses": [
                    "Orange juice and beverages",
                    "Marmalade and preserves",
                    "Salads and desserts",
                    "Cooking and baking",
                    "Essential oils and fragrances"
                ],
                "seasonal_info": {
                    "peak_season": "Winter",
                    "availability": "Year-round in most regions",
                    "storage": "Store at room temperature for 1-2 weeks, refrigerate for longer"
                },
                "ripeness_indicators": {
                    "ripe": "Firm but slightly soft, bright orange color, sweet citrus aroma",
                    "unripe": "Hard flesh, green color, no aroma",
                    "overripe": "Soft flesh, wrinkled skin, fermented smell"
                },
                "allergies": [
                    "Rare: Citrus allergy",
                    "Cross-reactivity with other citrus fruits"
                ],
                "medical_conditions": {
                    "acid_reflux": "May aggravate symptoms",
                    "immune": "Excellent source of vitamin C for immunity",
                    "digestive": "Good source of fiber",
                    "heart": "May help reduce heart disease risk"
                },
                "storage_tips": [
                    "Store at room temperature for immediate use",
                    "Refrigerate for extended storage",
                    "Keep away from ethylene-producing fruits",
                    "Check regularly for mold or spoilage"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Peel by hand or with a knife",
                    "Remove seeds before eating",
                    "Segment for salads or desserts",
                    "Juice for beverages"
                ]
            },
            "strawberry": {
                "name": "Strawberry",
                "scientific_name": "Fragaria × ananassa",
                "category": "Berry",
                "origin": "Europe",
                "nutrition": {
                    "calories": "32 per 100g",
                    "vitamins": "Vitamin C (58.8mg), Vitamin K (2.2mcg), Vitamin B6 (0.047mg)",
                    "minerals": "Potassium (153mg), Calcium (16mg), Iron (0.41mg), Phosphorus (24mg)",
                    "fiber": "2g per 100g",
                    "protein": "0.67g per 100g",
                    "carbs": "8g per 100g",
                    "fat": "0.3g per 100g",
                    "sugar": "4.9g per 100g"
                },
                "health_benefits": [
                    "Excellent source of vitamin C for immune support",
                    "Rich in antioxidants and polyphenols",
                    "Good source of manganese for bone health",
                    "May help reduce inflammation",
                    "Low in calories and high in nutrients"
                ],
                "health_alerts": [
                    "May contain pesticide residues - wash thoroughly",
                    "High in natural sugars",
                    "May cause allergic reactions in sensitive individuals",
                    "Can cause digestive upset if consumed in excess"
                ],
                "cooking_advice": "Wash thoroughly before eating. Can be eaten raw, in desserts, or juiced. Remove leaves and stems. Best when fresh and ripe.",
                "cultural_uses": [
                    "Strawberry shortcake and desserts",
                    "Smoothies and shakes",
                    "Jams and preserves",
                    "Salads and fruit bowls",
                    "Ice cream and sorbets"
                ],
                "seasonal_info": {
                    "peak_season": "Spring to early summer",
                    "availability": "Year-round in most regions",
                    "storage": "Refrigerate immediately, consume within 3-5 days"
                },
                "ripeness_indicators": {
                    "ripe": "Bright red color, sweet aroma, firm flesh",
                    "unripe": "White or green color, hard flesh, no aroma",
                    "overripe": "Dark red color, soft flesh, fermented smell"
                },
                "allergies": [
                    "Common: Oral allergy syndrome",
                    "Cross-reactivity with birch pollen"
                ],
                "medical_conditions": {
                    "diabetes": "Moderate glycemic index",
                    "immune": "Excellent source of vitamin C",
                    "heart": "May help reduce heart disease risk",
                    "digestive": "Good source of fiber"
                },
                "storage_tips": [
                    "Refrigerate immediately after purchase",
                    "Don't wash until ready to eat",
                    "Store in single layer to prevent bruising",
                    "Consume within 3-5 days",
                    "Freeze for longer storage"
                ],
                "preparation_tips": [
                    "Wash gently under running water",
                    "Remove leaves and stems",
                    "Pat dry before serving",
                    "Slice for salads or desserts",
                    "Use in smoothies or baking"
                ]
            },
            "carrot": {
                "name": "Carrot",
                "scientific_name": "Daucus carota",
                "category": "Root Vegetable",
                "origin": "Central Asia",
                "nutrition": {
                    "calories": "41 per 100g",
                    "vitamins": "Vitamin A (835mcg), Vitamin C (5.9mg), Vitamin K (13.2mcg)",
                    "minerals": "Potassium (320mg), Calcium (33mg), Iron (0.3mg), Phosphorus (35mg)",
                    "fiber": "2.8g per 100g",
                    "protein": "0.93g per 100g",
                    "carbs": "10g per 100g",
                    "fat": "0.24g per 100g",
                    "sugar": "4.7g per 100g"
                },
                "health_benefits": [
                    "Excellent source of beta-carotene for eye health",
                    "Rich in vitamin A for immune support",
                    "Good source of fiber for digestive health",
                    "May help reduce risk of certain cancers",
                    "Low in calories and fat"
                ],
                "health_alerts": [
                    "High in vitamin A - may cause orange skin if consumed excessively",
                    "May contain pesticide residues - wash thoroughly",
                    "High in oxalates - avoid if kidney stones",
                    "Can cause digestive upset if consumed in excess"
                ],
                "cooking_advice": "Wash and peel before eating. Can be eaten raw, cooked, or juiced. Best when fresh and crisp. Cooking increases beta-carotene availability.",
                "cultural_uses": [
                    "Carrot cake and desserts",
                    "Juices and smoothies",
                    "Soups and stews",
                    "Salads and crudités",
                    "Roasted vegetables"
                ],
                "seasonal_info": {
                    "peak_season": "Autumn to winter",
                    "availability": "Year-round in most regions",
                    "storage": "Store in cool, dry place for weeks, refrigerate for months"
                },
                "ripeness_indicators": {
                    "ripe": "Firm flesh, bright orange color, sweet aroma",
                    "unripe": "Hard flesh, pale color, no aroma",
                    "overripe": "Soft flesh, wrinkled skin, bitter taste"
                },
                "allergies": [
                    "Rare: Carrot allergy",
                    "Cross-reactivity with other umbellifers"
                ],
                "medical_conditions": {
                    "vision": "Excellent for eye health due to vitamin A",
                    "digestive": "High fiber content aids digestion",
                    "immune": "Good source of vitamin A",
                    "heart": "May help reduce heart disease risk"
                },
                "storage_tips": [
                    "Store in cool, dry place",
                    "Remove green tops before storing",
                    "Keep away from ethylene-producing fruits",
                    "Refrigerate for extended storage",
                    "Check regularly for spoilage"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Peel if desired",
                    "Remove any damaged areas",
                    "Slice or dice for cooking",
                    "Use in salads, soups, or as snacks"
                ]
            },
            "potato": {
                "name": "Potato",
                "scientific_name": "Solanum tuberosum",
                "category": "Tuber Vegetable",
                "origin": "South America",
                "nutrition": {
                    "calories": "77 per 100g",
                    "vitamins": "Vitamin C (19.7mg), Vitamin B6 (0.25mg), Vitamin B1 (0.081mg)",
                    "minerals": "Potassium (421mg), Calcium (12mg), Iron (0.81mg), Phosphorus (57mg)",
                    "fiber": "2.2g per 100g",
                    "protein": "2g per 100g",
                    "carbs": "17g per 100g",
                    "fat": "0.1g per 100g",
                    "sugar": "0.8g per 100g"
                },
                "health_benefits": [
                    "Good source of potassium for heart health",
                    "Rich in vitamin C for immune support",
                    "Contains resistant starch for gut health",
                    "May help regulate blood pressure",
                    "Low in fat and calories"
                ],
                "health_alerts": [
                    "Never eat raw - contains toxic compounds",
                    "Remove green parts and sprouts - contain solanine",
                    "High glycemic index - consume in moderation",
                    "May cause digestive upset if consumed in excess"
                ],
                "cooking_advice": "Always cook before eating. Can be boiled, baked, fried, or mashed. Remove green parts and sprouts. Best when cooked thoroughly.",
                "cultural_uses": [
                    "French fries and chips",
                    "Mashed potatoes",
                    "Baked potatoes",
                    "Stews and soups",
                    "Potato salads"
                ],
                "seasonal_info": {
                    "peak_season": "Autumn",
                    "availability": "Year-round in most regions",
                    "storage": "Store in cool, dark place for months"
                },
                "ripeness_indicators": {
                    "ripe": "Firm flesh, smooth skin, no sprouts",
                    "unripe": "Hard flesh, green color, no sprouts",
                    "overripe": "Soft flesh, sprouts, green color"
                },
                "allergies": [
                    "Rare: Potato allergy",
                    "Cross-reactivity with other nightshades"
                ],
                "medical_conditions": {
                    "diabetes": "High glycemic index, consume in moderation",
                    "digestive": "Good source of resistant starch when cooled",
                    "heart": "Good source of potassium",
                    "immune": "Good source of vitamin C"
                },
                "storage_tips": [
                    "Store in cool, dark, dry place",
                    "Keep away from light to prevent greening",
                    "Don't store in plastic bags",
                    "Check regularly for sprouts or spoilage",
                    "Store separately from onions"
                ],
                "preparation_tips": [
                    "Wash under running water",
                    "Remove any green parts or sprouts",
                    "Peel if desired",
                    "Cut into uniform pieces for even cooking",
                    "Cook thoroughly before eating"
                ]
            },
            "onion": {
                "name": "Onion",
                "scientific_name": "Allium cepa",
                "category": "Bulb Vegetable",
                "origin": "Central Asia",
                "nutrition": {
                    "calories": "40 per 100g",
                    "vitamins": "Vitamin C (7.4mg), Vitamin B6 (0.12mg), Vitamin B1 (0.046mg)",
                    "minerals": "Potassium (146mg), Calcium (23mg), Iron (0.21mg), Phosphorus (29mg)",
                    "fiber": "1.7g per 100g",
                    "protein": "1.1g per 100g",
                    "carbs": "9g per 100g",
                    "fat": "0.1g per 100g",
                    "sugar": "4.2g per 100g"
                },
                "health_benefits": [
                    "Rich in antioxidants and sulfur compounds",
                    "May help reduce risk of certain cancers",
                    "Good source of vitamin C for immune support",
                    "May help lower blood pressure",
                    "Contains prebiotics for gut health"
                ],
                "health_alerts": [
                    "May cause eye irritation when cutting",
                    "Can cause bad breath and body odor",
                    "May cause digestive upset in sensitive individuals",
                    "High in FODMAPs - avoid if IBS"
                ],
                "cooking_advice": "Peel outer layers before use. Can be eaten raw or cooked. Store in cool, dry place. Best when fresh and firm.",
                "cultural_uses": [
                    "Soups and stews",
                    "Salads and sandwiches",
                    "Stir-fries and sautés",
                    "Pickles and condiments",
                    "Caramelized onions"
                ],
                "seasonal_info": {
                    "peak_season": "Summer to autumn",
                    "availability": "Year-round in most regions",
                    "storage": "Store in cool, dry place for months"
                },
                "ripeness_indicators": {
                    "ripe": "Firm flesh, dry outer skin, no sprouts",
                    "unripe": "Soft flesh, moist skin, no sprouts",
                    "overripe": "Soft flesh, sprouts, moldy spots"
                },
                "allergies": [
                    "Rare: Onion allergy",
                    "Cross-reactivity with other alliums"
                ],
                "medical_conditions": {
                    "digestive": "May cause gas and bloating",
                    "immune": "Contains compounds that support immune health",
                    "heart": "May help reduce heart disease risk",
                    "cancer": "May help reduce risk of certain cancers"
                },
                "storage_tips": [
                    "Store in cool, dry, well-ventilated place",
                    "Keep away from light to prevent sprouting",
                    "Don't store in plastic bags",
                    "Check regularly for sprouts or spoilage",
                    "Store separately from potatoes"
                ],
                "preparation_tips": [
                    "Cut off root and stem ends",
                    "Peel outer layers",
                    "Slice or dice as needed",
                    "Use in cooking or raw in salads",
                    "Caramelize for sweet flavor"
                ]
            }
        }
    
    def get_comprehensive_info(self, item_name: str) -> Dict[str, Any]:
        """Get comprehensive information for a specific fruit or vegetable"""
        item_name_lower = item_name.lower().strip()
        
        # Try exact match first
        if item_name_lower in self.info_database:
            return self.info_database[item_name_lower]
        
        # Try partial matches
        for key, info in self.info_database.items():
            if key in item_name_lower or item_name_lower in key:
                return info
        
        # Try common variations
        variations = {
            "apples": "apple",
            "bananas": "banana",
            "tomatoes": "tomato",
            "oranges": "orange",
            "strawberries": "strawberry",
            "carrots": "carrot",
            "potatoes": "potato",
            "onions": "onion"
        }
        
        if item_name_lower in variations:
            return self.info_database[variations[item_name_lower]]
        
        # Return default information if no match found
        return self._get_default_info(item_name)
    
    def _get_default_info(self, item_name: str) -> Dict[str, Any]:
        """Get default information for unknown items"""
        return {
            "name": item_name.title(),
            "scientific_name": "Unknown",
            "category": "Fruit/Vegetable",
            "origin": "Unknown",
            "nutrition": {
                "calories": "Varies by type",
                "vitamins": "Rich in various vitamins",
                "minerals": "Contains essential minerals",
                "fiber": "Good source of dietary fiber",
                "protein": "Contains some protein",
                "carbs": "Contains carbohydrates",
                "fat": "Low in fat",
                "sugar": "Contains natural sugars"
            },
            "health_benefits": [
                "Good source of essential nutrients",
                "Contains antioxidants",
                "Supports overall health",
                "Low in calories"
            ],
            "health_alerts": [
                "Wash thoroughly before consumption",
                "May cause allergic reactions in sensitive individuals",
                "Consume in moderation"
            ],
            "cooking_advice": "Wash thoroughly before consumption. Can be eaten raw or cooked depending on type. Best when fresh and ripe.",
            "cultural_uses": [
                "Fresh consumption",
                "Cooking and baking",
                "Juices and beverages",
                "Various culinary uses"
            ],
            "seasonal_info": {
                "peak_season": "Varies by type",
                "availability": "Year-round in most regions",
                "storage": "Store according to type"
            },
            "ripeness_indicators": {
                "ripe": "Firm flesh, good color, sweet aroma",
                "unripe": "Hard flesh, pale color, no aroma",
                "overripe": "Soft flesh, dark spots, fermented smell"
            },
            "allergies": [
                "Rare allergies possible",
                "Consult doctor if allergic reactions occur"
            ],
            "medical_conditions": {
                "general": "Generally healthy food choice",
                "digestive": "Good source of fiber",
                "immune": "Contains vitamins and minerals"
            },
            "storage_tips": [
                "Store in cool, dry place",
                "Keep away from direct sunlight",
                "Check regularly for spoilage",
                "Consume within recommended time"
            ],
            "preparation_tips": [
                "Wash under running water",
                "Remove any damaged areas",
                "Prepare according to type",
                "Use in various culinary applications"
            ]
        }
    
    def get_seasonal_info(self, item_name: str) -> Dict[str, Any]:
        """Get seasonal information for an item"""
        info = self.get_comprehensive_info(item_name)
        seasonal_info = info.get("seasonal_info", {})
        
        current_month = datetime.now().month
        if current_month in [3, 4, 5]:
            season = "Spring"
        elif current_month in [6, 7, 8]:
            season = "Summer"
        elif current_month in [9, 10, 11]:
            season = "Autumn"
        else:
            season = "Winter"
        
        return {
            "current_season": season,
            "peak_season": seasonal_info.get("peak_season", "Varies"),
            "availability": seasonal_info.get("availability", "Year-round"),
            "storage": seasonal_info.get("storage", "Store according to type"),
            "is_seasonal": season.lower() in seasonal_info.get("peak_season", "").lower()
        }
    
    def get_ripeness_analysis(self, item_name: str, ripeness_level: str) -> Dict[str, Any]:
        """Get detailed ripeness analysis for an item"""
        info = self.get_comprehensive_info(item_name)
        ripeness_indicators = info.get("ripeness_indicators", {})
        
        return {
            "level": ripeness_level,
            "indicators": ripeness_indicators.get(ripeness_level.lower(), "Unknown"),
            "recommendations": self._get_ripeness_recommendations(ripeness_level),
            "storage_advice": info.get("storage_tips", [])
        }
    
    def _get_ripeness_recommendations(self, ripeness_level: str) -> List[str]:
        """Get recommendations based on ripeness level"""
        recommendations = {
            "ripe": [
                "Perfect for immediate consumption",
                "Best flavor and texture",
                "Use within 2-3 days"
            ],
            "unripe": [
                "Allow to ripen at room temperature",
                "Check daily for ripeness",
                "Avoid refrigeration until ripe"
            ],
            "overripe": [
                "Use immediately or discard",
                "Good for cooking or baking",
                "Check for spoilage"
            ]
        }
        
        return recommendations.get(ripeness_level.lower(), [
            "Consume according to ripeness level",
            "Check for quality before eating"
        ])
    
    def get_quality_assessment(self, item_name: str, quality_score: float) -> Dict[str, Any]:
        """Get detailed quality assessment for an item"""
        info = self.get_comprehensive_info(item_name)
        
        if quality_score >= 0.8:
            quality_level = "Excellent"
            quality_description = "Perfect condition, no defects detected"
        elif quality_score >= 0.6:
            quality_level = "Good"
            quality_description = "Good condition, minor imperfections"
        elif quality_score >= 0.4:
            quality_level = "Fair"
            quality_description = "Acceptable condition, some imperfections"
        else:
            quality_level = "Poor"
            quality_description = "Poor condition, significant defects"
        
        return {
            "level": quality_level,
            "score": f"{quality_score * 100:.1f}%",
            "description": quality_description,
            "defects": [] if quality_score >= 0.8 else ["Minor imperfections detected"],
            "recommendations": self._get_quality_recommendations(quality_level)
        }
    
    def _get_quality_recommendations(self, quality_level: str) -> List[str]:
        """Get recommendations based on quality level"""
        recommendations = {
            "excellent": [
                "Perfect for fresh consumption",
                "Ideal for salads and raw preparations",
                "Store properly to maintain quality"
            ],
            "good": [
                "Good for most culinary uses",
                "Minor imperfections don't affect taste",
                "Use within recommended time"
            ],
            "fair": [
                "Suitable for cooking and baking",
                "Remove any damaged areas",
                "Use soon to prevent further deterioration"
            ],
            "poor": [
                "Check carefully before use",
                "Remove all damaged areas",
                "Consider discarding if severely damaged"
            ]
        }
        
        return recommendations.get(quality_level.lower(), [
            "Assess quality before consumption",
            "Use according to condition"
        ])
    
    def get_edibility_score(self, item_name: str, ripeness: str, quality_score: float, confidence: float) -> Dict[str, Any]:
        """Calculate comprehensive edibility score"""
        info = self.get_comprehensive_info(item_name)
        
        # Base score from model confidence
        base_score = confidence
        
        # Adjust for ripeness
        ripeness_scores = {
            "ripe": 1.0,
            "moderately ripe": 0.7,
            "unripe": 0.3,
            "overripe": 0.5,
            "unknown": 0.5
        }
        ripeness_score = ripeness_scores.get(ripeness.lower(), 0.5)
        
        # Adjust for quality
        quality_score_normalized = quality_score
        
        # Calculate final score
        final_score = (base_score * 0.4 + ripeness_score * 0.3 + quality_score_normalized * 0.3)
        final_score = min(1.0, max(0.0, final_score))
        
        # Determine edibility level
        if final_score >= 0.8:
            edibility_level = "Excellent"
            edibility_description = "Safe and recommended for consumption"
        elif final_score >= 0.6:
            edibility_level = "Good"
            edibility_description = "Safe for consumption with minor considerations"
        elif final_score >= 0.4:
            edibility_level = "Fair"
            edibility_description = "Consume with caution, check for defects"
        else:
            edibility_level = "Poor"
            edibility_description = "Not recommended for consumption"
        
        return {
            "score": f"{final_score * 100:.1f}%",
            "level": edibility_level,
            "description": edibility_description,
            "factors": {
                "detection_confidence": f"{confidence * 100:.1f}%",
                "ripeness": ripeness,
                "quality": f"{quality_score * 100:.1f}%"
            },
            "recommendations": self._get_edibility_recommendations(edibility_level)
        }
    
    def _get_edibility_recommendations(self, edibility_level: str) -> List[str]:
        """Get recommendations based on edibility level"""
        recommendations = {
            "excellent": [
                "Safe for immediate consumption",
                "Perfect for fresh preparations",
                "Enjoy with confidence"
            ],
            "good": [
                "Safe for consumption",
                "Minor considerations apply",
                "Check for any defects before eating"
            ],
            "fair": [
                "Consume with caution",
                "Check thoroughly for defects",
                "Consider cooking to improve safety"
            ],
            "poor": [
                "Not recommended for consumption",
                "Discard if severely damaged",
                "Consult food safety guidelines"
            ]
        }
        
        return recommendations.get(edibility_level.lower(), [
            "Assess carefully before consumption",
            "Follow food safety guidelines"
        ])
    
    def get_all_items(self) -> List[str]:
        """Get list of all available items in the database"""
        return list(self.info_database.keys())
    
    def search_items(self, query: str) -> List[str]:
        """Search for items matching a query"""
        query_lower = query.lower()
        matches = []
        
        for item_name, info in self.info_database.items():
            if (query_lower in item_name or 
                query_lower in info.get("name", "").lower() or
                query_lower in info.get("scientific_name", "").lower() or
                query_lower in info.get("category", "").lower()):
                matches.append(item_name)
        
        return matches
