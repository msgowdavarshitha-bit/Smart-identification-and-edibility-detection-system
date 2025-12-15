#!/usr/bin/env python3
"""
Demonstration script for the enhanced fruit and vegetable information extraction system.
This script shows how the comprehensive information is extracted and displayed.
"""

import json
from fruit_info_database import FruitVegetableInfoDatabase

def demonstrate_comprehensive_info():
    """Demonstrate the comprehensive information extraction system"""
    
    print("=" * 80)
    print("ENHANCED FRUIT & VEGETABLE INFORMATION EXTRACTION SYSTEM")
    print("=" * 80)
    
    # Initialize the database
    db = FruitVegetableInfoDatabase()
    
    # Test items
    test_items = ["Rambutan", "Apple", "Banana", "Tomato", "Orange", "Strawberry", "Carrot", "Potato", "Onion"]
    
    for item in test_items:
        print(f"\n{'='*60}")
        print(f"DETECTED ITEM: {item.upper()}")
        print(f"{'='*60}")
        
        # Get comprehensive information
        info = db.get_comprehensive_info(item)
        
        # Display basic information
        print(f"\n📋 BASIC INFORMATION:")
        print(f"   Name: {info.get('name', 'Unknown')}")
        print(f"   Scientific Name: {info.get('scientific_name', 'Unknown')}")
        print(f"   Category: {info.get('category', 'Unknown')}")
        print(f"   Origin: {info.get('origin', 'Unknown')}")
        
        # Display nutritional information
        print(f"\n🥗 NUTRITIONAL INFORMATION:")
        nutrition = info.get('nutrition', {})
        for key, value in nutrition.items():
            print(f"   {key.replace('_', ' ').title()}: {value}")
        
        # Display health benefits
        print(f"\n💚 HEALTH BENEFITS:")
        benefits = info.get('health_benefits', [])
        for benefit in benefits:
            print(f"   ✓ {benefit}")
        
        # Display health alerts
        print(f"\n⚠️  HEALTH ALERTS:")
        alerts = info.get('health_alerts', [])
        for alert in alerts:
            print(f"   ⚠ {alert}")
        
        # Display cooking advice
        print(f"\n🍳 COOKING & CONSUMPTION ADVICE:")
        print(f"   {info.get('cooking_advice', 'No advice available')}")
        
        # Display cultural uses
        print(f"\n🌍 CULTURAL USES:")
        uses = info.get('cultural_uses', [])
        for use in uses:
            print(f"   • {use}")
        
        # Display seasonal information
        print(f"\n📅 SEASONAL INFORMATION:")
        seasonal = db.get_seasonal_info(item)
        print(f"   Current Season: {seasonal.get('current_season', 'Unknown')}")
        print(f"   Peak Season: {seasonal.get('peak_season', 'Unknown')}")
        print(f"   Availability: {seasonal.get('availability', 'Unknown')}")
        print(f"   Storage: {seasonal.get('storage', 'Unknown')}")
        
        # Display ripeness analysis
        print(f"\n🍎 RIPENESS ANALYSIS:")
        ripeness_analysis = db.get_ripeness_analysis(item, "Ripe")
        print(f"   Level: {ripeness_analysis.get('level', 'Unknown')}")
        print(f"   Indicators: {ripeness_analysis.get('indicators', 'Unknown')}")
        print(f"   Recommendations:")
        for rec in ripeness_analysis.get('recommendations', []):
            print(f"     • {rec}")
        
        # Display quality assessment
        print(f"\n⭐ QUALITY ASSESSMENT:")
        quality_assessment = db.get_quality_assessment(item, 0.85)
        print(f"   Level: {quality_assessment.get('level', 'Unknown')}")
        print(f"   Score: {quality_assessment.get('score', 'Unknown')}")
        print(f"   Description: {quality_assessment.get('description', 'Unknown')}")
        print(f"   Recommendations:")
        for rec in quality_assessment.get('recommendations', []):
            print(f"     • {rec}")
        
        # Display edibility score
        print(f"\n✅ EDIBILITY SCORE:")
        edibility = db.get_edibility_score(item, "Ripe", 0.85, 0.92)
        print(f"   Score: {edibility.get('score', 'Unknown')}")
        print(f"   Level: {edibility.get('level', 'Unknown')}")
        print(f"   Description: {edibility.get('description', 'Unknown')}")
        print(f"   Factors:")
        factors = edibility.get('factors', {})
        for factor, value in factors.items():
            print(f"     • {factor.replace('_', ' ').title()}: {value}")
        print(f"   Recommendations:")
        for rec in edibility.get('recommendations', []):
            print(f"     • {rec}")
        
        # Display storage tips
        print(f"\n📦 STORAGE TIPS:")
        storage_tips = info.get('storage_tips', [])
        for tip in storage_tips:
            print(f"   💡 {tip}")
        
        # Display preparation tips
        print(f"\n🔪 PREPARATION TIPS:")
        prep_tips = info.get('preparation_tips', [])
        for tip in prep_tips:
            print(f"   🔪 {tip}")
        
        # Display allergies
        print(f"\n🤧 ALLERGY INFORMATION:")
        allergies = info.get('allergies', [])
        for allergy in allergies:
            print(f"   ⚠ {allergy}")
        
        # Display medical conditions
        print(f"\n🏥 MEDICAL CONSIDERATIONS:")
        medical = info.get('medical_conditions', {})
        for condition, advice in medical.items():
            print(f"   {condition.replace('_', ' ').title()}: {advice}")
        
        print(f"\n{'-'*60}")

def demonstrate_search_functionality():
    """Demonstrate the search functionality"""
    
    print(f"\n{'='*80}")
    print("SEARCH FUNCTIONALITY DEMONSTRATION")
    print(f"{'='*80}")
    
    db = FruitVegetableInfoDatabase()
    
    # Test searches
    search_queries = ["apple", "tropical", "citrus", "root", "berry"]
    
    for query in search_queries:
        print(f"\n🔍 Searching for: '{query}'")
        results = db.search_items(query)
        if results:
            print(f"   Found {len(results)} items:")
            for item in results:
                info = db.get_comprehensive_info(item)
                print(f"     • {info.get('name', item)} ({info.get('category', 'Unknown')})")
        else:
            print(f"   No items found for '{query}'")

def demonstrate_api_response_format():
    """Demonstrate the API response format"""
    
    print(f"\n{'='*80}")
    print("API RESPONSE FORMAT DEMONSTRATION")
    print(f"{'='*80}")
    
    db = FruitVegetableInfoDatabase()
    
    # Simulate a detection result
    item_name = "Rambutan"
    confidence = 0.981
    ripeness_level = "Unripe"
    quality_score = 1.0
    
    print(f"\n📊 DETECTION RESULT FOR: {item_name.upper()}")
    print(f"{'='*60}")
    
    # Get all the information that would be returned by the API
    comprehensive_info = db.get_comprehensive_info(item_name)
    seasonal_info = db.get_seasonal_info(item_name)
    ripeness_analysis = db.get_ripeness_analysis(item_name, ripeness_level)
    quality_assessment = db.get_quality_assessment(item_name, quality_score)
    edibility_score = db.get_edibility_score(item_name, ripeness_level, quality_score, confidence)
    
    # Create the API response structure
    api_response = {
        "success": True,
        "detection": {
            "name": item_name,
            "confidence": confidence,
            "ripeness": {
                "level": ripeness_level,
                "analysis": ripeness_analysis,
                "confidence": "N/A"
            },
            "quality": {
                "level": quality_assessment.get("level", "Unknown"),
                "score": quality_assessment.get("score", "N/A"),
                "assessment": quality_assessment,
                "defects": []
            },
            "edibility_score": edibility_score,
            "nutrition_info": comprehensive_info.get("nutrition", {}),
            "health_benefits": comprehensive_info.get("health_benefits", []),
            "health_alerts": comprehensive_info.get("health_alerts", []),
            "cooking_advice": comprehensive_info.get("cooking_advice", ""),
            "seasonal_info": seasonal_info,
            "cultural_uses": comprehensive_info.get("cultural_uses", []),
            "allergies": comprehensive_info.get("allergies", []),
            "medical_conditions": comprehensive_info.get("medical_conditions", {}),
            "storage_tips": comprehensive_info.get("storage_tips", []),
            "preparation_tips": comprehensive_info.get("preparation_tips", []),
            "scientific_name": comprehensive_info.get("scientific_name", "Unknown"),
            "category": comprehensive_info.get("category", "Fruit/Vegetable"),
            "origin": comprehensive_info.get("origin", "Unknown")
        },
        "message": f"Successfully detected {item_name}"
    }
    
    # Display the structured response
    print(f"\n📋 API RESPONSE STRUCTURE:")
    print(json.dumps(api_response, indent=2, ensure_ascii=False))
    
    # Display the formatted information as it would appear in the UI
    print(f"\n🎨 UI DISPLAY FORMAT:")
    print(f"{'='*60}")
    print(f"🍎 {item_name}")
    print(f"   Confidence: {confidence * 100:.1f}%")
    print(f"   {edibility_score.get('score', 'N/A')} Edible")
    print(f"   {comprehensive_info.get('scientific_name', 'Unknown')} | {comprehensive_info.get('category', 'Fruit/Vegetable')} | {comprehensive_info.get('origin', 'Unknown')}")
    
    print(f"\n🍎 RIPENESS ANALYSIS:")
    print(f"   Ripeness Level: {ripeness_level}")
    print(f"   Confidence: N/A")
    print(f"   Detailed ripeness analysis")
    
    print(f"\n⭐ QUALITY ASSESSMENT:")
    print(f"   Quality Level: {quality_assessment.get('level', 'Unknown')}")
    print(f"   Quality Score: {quality_assessment.get('score', 'N/A')}")
    print(f"   No defects detected")
    
    print(f"\n🥗 NUTRITIONAL INFORMATION:")
    nutrition = comprehensive_info.get("nutrition", {})
    for key, value in nutrition.items():
        print(f"   {key.replace('_', ' ').upper()}")
        print(f"   {value}")
    
    print(f"\n⚠️  HEALTH ALERTS:")
    for alert in comprehensive_info.get("health_alerts", []):
        print(f"   {alert}")
    
    print(f"\n🍳 COOKING & CONSUMPTION ADVICE:")
    print(f"   {comprehensive_info.get('cooking_advice', 'No advice available')}")
    print(f"   Cultural Uses: {', '.join(comprehensive_info.get('cultural_uses', []))}")
    
    print(f"\n📅 SEASONAL INFORMATION:")
    print(f"   Current Season: {seasonal_info.get('current_season', 'Unknown')}")
    
    print(f"\n🏥 MEDICAL CONSIDERATIONS:")
    print(f"   General: Generally healthy food choice")
    
    print(f"\n🤧 ALLERGY INFORMATION:")
    for allergy in comprehensive_info.get("allergies", []):
        print(f"   {allergy}")

if __name__ == "__main__":
    # Run all demonstrations
    demonstrate_comprehensive_info()
    demonstrate_search_functionality()
    demonstrate_api_response_format()
    
    print(f"\n{'='*80}")
    print("DEMONSTRATION COMPLETE!")
    print("The enhanced system now provides comprehensive information")
    print("about detected fruits and vegetables in the requested format.")
    print(f"{'='*80}")
