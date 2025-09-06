#!/usr/bin/env python3
"""
Interactive demo for Resellpur AI Marketplace Agents.
Allows real-time user interaction with both agents.
"""

import pandas as pd
import json
from typing import Dict, Any

from config import config
from agents import price_suggester, chat_moderator, llm_client

def validate_setup() -> bool:
    """Validate that the application is properly configured."""
    print("Validating application setup...")
    
    # Check API key
    if not config.validate_config():
        print("❌ Configuration validation failed.")
        return False
    
    # Check LLM availability
    if not llm_client.is_available():
        print("❌ LLM client is not available.")
        return False
    
    print("✅ Application setup is valid.")
    return True

def get_product_input() -> Dict[str, Any]:
    """Get product details from user input."""
    print("\n" + "="*60)
    print("PRICE SUGGESTION AGENT")
    print("="*60)
    print("Please provide product details for price suggestion:")
    
    try:
        title = input("Product Title: ").strip()
        category = input("Category (Mobile/Laptop/Electronics/Camera/Fashion/Furniture): ").strip()
        brand = input("Brand: ").strip()
        condition = input("Condition (Good/Like New/Fair): ").strip()
        age_months = int(input("Age in months: ").strip())
        asking_price = int(input("Current asking price (₹): ").strip())
        location = input("Location: ").strip()
        
        return {
            'title': title,
            'category': category,
            'brand': brand,
            'condition': condition,
            'age_months': age_months,
            'asking_price': asking_price,
            'location': location
        }
    except ValueError as e:
        print(f"❌ Invalid input: {e}")
        return None
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return None

def get_message_input() -> str:
    """Get chat message from user input."""
    print("\n" + "="*60)
    print("CHAT MODERATION AGENT")
    print("="*60)
    print("Enter a chat message to moderate:")
    
    try:
        message = input("Message: ").strip()
        return message
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return None

def run_price_suggestion():
    """Run price suggestion with user input."""
    product_data = get_product_input()
    if not product_data:
        return
    
    print(f"\nAnalyzing: {product_data['title']} (₹{product_data['asking_price']})")
    print("Processing with AI agent...")
    
    # Convert to pandas Series for compatibility
    product_series = pd.Series(product_data)
    
    suggestion = price_suggester.get_price_suggestion(product_series)
    
    if "error" in suggestion:
        print(f"❌ Error: {suggestion['error']}")
    else:
        print(f"\n✅ AI Price Suggestion:")
        print(f"   Fair Price Range: {suggestion.get('fair_price_range', 'N/A')}")
        print(f"   Reasoning: {suggestion.get('reasoning', 'N/A')}")
        
        # Compare with asking price
        asking_price = product_data['asking_price']
        print(f"\n📊 Analysis:")
        print(f"   Your asking price: ₹{asking_price:,}")
        print(f"   AI suggestion: {suggestion.get('fair_price_range', 'N/A')}")

def run_chat_moderation():
    """Run chat moderation with user input."""
    message = get_message_input()
    if not message:
        return
    
    print(f"\nModerating: '{message}'")
    print("Processing with AI agent...")
    
    result = chat_moderator.moderate_message(message)
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
    else:
        status = result.get('status', 'Unknown')
        reason = result.get('reason', 'N/A')
        
        # Color coding for status
        if status == "Safe":
            print(f"✅ Status: {status}")
        elif status == "Mobile Number":
            print(f"⚠️  Status: {status}")
        else:
            print(f"❌ Status: {status}")
        
        print(f"   Reason: {reason}")

def show_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("🚀 RESELLPUR AI MARKETPLACE AGENTS")
    print("="*60)
    print("Choose an option:")
    print("1. 💰 Get Price Suggestion")
    print("2. 🛡️  Moderate Chat Message")
    print("3. 🎯 Run Both Agents (Demo)")
    print("4. 👋 Exit")
    print("="*60)

def run_demo():
    """Run a quick demo with sample data."""
    print("\n" + "="*60)
    print("QUICK DEMO")
    print("="*60)
    
    # Demo Price Suggestion
    print("\n1. Price Suggestion Demo:")
    demo_product = {
        'title': 'iPhone 12',
        'category': 'Mobile',
        'brand': 'Apple',
        'condition': 'Good',
        'age_months': 24,
        'asking_price': 35000,
        'location': 'Mumbai'
    }
    
    product_series = pd.Series(demo_product)
    suggestion = price_suggester.get_price_suggestion(product_series)
    
    if "error" not in suggestion:
        print(f"   Product: {demo_product['title']}")
        print(f"   Asking Price: ₹{demo_product['asking_price']:,}")
        print(f"   AI Suggestion: {suggestion.get('fair_price_range', 'N/A')}")
    
    # Demo Chat Moderation
    print("\n2. Chat Moderation Demo:")
    demo_messages = [
        "Is this still available?",
        "You are a moron.",
        "Call me on 9876543210"
    ]
    
    for msg in demo_messages:
        result = chat_moderator.moderate_message(msg)
        if "error" not in result:
            status = result.get('status', 'Unknown')
            print(f"   '{msg}' -> {status}")

def main():
    """Main interactive loop."""
    print("🚀 Starting Resellpur AI Marketplace Agents")
    print("Real-time AI-powered price suggestion and chat moderation")
    print("Built with Groq API and LangChain")
    
    if not validate_setup():
        return
    
    while True:
        try:
            show_menu()
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == "1":
                run_price_suggestion()
            elif choice == "2":
                run_chat_moderation()
            elif choice == "3":
                run_demo()
            elif choice == "4":
                print("\n👋 Thank you for using Resellpur AI Agents!")
                break
            else:
                print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()
