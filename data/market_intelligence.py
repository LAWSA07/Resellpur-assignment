"""
Market intelligence data for price suggestion agent.
Contains synthesized market data from various Indian marketplaces.
"""

MARKET_INTELLIGENCE = {
    "Mobile": {
        "Apple": {
            "summary": "The iPhone 12 shows significant price variance on peer-to-peer sites like OLX, ranging from ₹17,000 to ₹39,000 depending on condition, storage, and seller. Professional refurbished platforms like Cashify offer a more stable baseline, listing models around ₹21,700 with a warranty, which suggests a reliable fair market value."
        },
        "Samsung": {
            "summary": "Samsung Galaxy series phones maintain good resale value, especially flagship models. Galaxy S21 series typically retains 60-70% of original value after 18-24 months depending on condition and market demand."
        },
        "Xiaomi": {
            "summary": "Redmi and Mi series phones have moderate resale value. Newer models (under 12 months) retain 70-80% value, while older models depreciate more significantly due to rapid model turnover."
        },
        "OnePlus": {
            "summary": "OnePlus phones have strong brand loyalty but depreciate faster than premium brands. Nord series models typically lose 40-50% value within 2-3 years."
        },
        "Motorola": {
            "summary": "Motorola phones, especially budget models, have limited resale value. G-series phones typically retain 30-40% of original value after 2+ years."
        }
    },
    "Laptop": {
        "Dell": {
            "summary": "Used Dell Inspiron laptops on OLX have a very wide price range, from as low as ₹12,000 for older generations (4th gen) to over ₹35,000 for recent models (11th/12th gen). The price is heavily influenced by the processor generation, RAM, and SSD presence."
        },
        "Apple": {
            "summary": "The MacBook Air 2020 with the M1 chip is a popular model. On OLX, prices range from ₹39,000 to ₹55,000. Cashify offers refurbished M1 MacBook Airs for around ₹44,700 to ₹58,700, often with a warranty, indicating a strong and stable resale value."
        },
        "HP": {
            "summary": "HP Pavilion series laptops, especially gaming models, maintain decent resale value. Gaming laptops retain 60-70% value for 1-2 years due to strong demand in the gaming community."
        }
    },
    "Electronics": {
        "Sony": {
            "summary": "Pre-owned PlayStation 4 consoles are widely available. Prices on marketplaces like OLX range from ₹15,000 to ₹25,000, often bundled with games and extra controllers. Specialized gaming stores like Gameloot sell pre-owned PS4 Slim 1TB models for around ₹19,000, providing a reliable price point for a standard configuration."
        },
        "LG": {
            "summary": "LG Smart TVs have moderate resale value. 43-inch models typically retain 50-60% of original value after 1-2 years, depending on model and condition."
        }
    },
    "Camera": {
        "Canon": {
            "summary": "Canon DSLR cameras, especially popular models like EOS series, maintain strong resale value. Entry-level DSLRs retain 70-80% value for 1-2 years due to consistent demand from photography enthusiasts."
        }
    },
    "Fashion": {
        "Nike": {
            "summary": "Nike shoes, especially popular models like Air Max, have good resale value in the sneaker market. Limited editions and popular colorways can even appreciate in value."
        },
        "Adidas": {
            "summary": "Adidas performance shoes like Ultraboost maintain decent resale value, typically 60-70% of original price for 6-12 months if in excellent condition."
        }
    },
    "Furniture": {
        "UrbanLadder": {
            "summary": "UrbanLadder furniture has moderate resale value. Sofa sets and dining tables typically retain 40-60% of original value after 3-4 years, depending on condition and market demand."
        },
        "Ikea": {
            "summary": "Ikea furniture has consistent but modest resale value. Popular items like dining tables retain 50-70% value for 2-3 years due to brand recognition and functionality."
        }
    },
    "Default": {
        "summary": "For this category, specific market data is not available. The price suggestion should be based on general depreciation principles for second-hand goods, considering age and condition."
    }
}

def get_market_context(category: str, brand: str) -> str:
    """
    Retrieve market intelligence for a specific product category and brand.
    
    Args:
        category: Product category (e.g., 'Mobile', 'Laptop')
        brand: Product brand (e.g., 'Apple', 'Samsung')
    
    Returns:
        Market intelligence summary string
    """
    return MARKET_INTELLIGENCE.get(category, {}).get(brand, {}).get(
        "summary", 
        MARKET_INTELLIGENCE["Default"]["summary"]
    )
