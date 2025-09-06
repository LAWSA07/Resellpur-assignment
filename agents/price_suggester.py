import json
import pandas as pd
from typing import Dict, Any, Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from agents.llm_client import llm_client
from data.market_intelligence import get_market_context

class PriceSuggesterAgent:
    def __init__(self):
        self.llm = llm_client.get_client()
        self._setup_prompt_template()
        self._setup_agent_chain()
    
    def _setup_prompt_template(self) -> None:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """You are an expert price analyst for the Resellpur second-hand marketplace. Your role is to provide fair and accurate price suggestions for used products based on market data and product condition.

You will receive:
1. Product details (title, category, brand, condition, age, asking price, location)
2. Market intelligence data for the specific product category and brand

Your task is to analyze this information and provide a fair price range suggestion.

Guidelines:
- Consider the product's age, condition, brand reputation, and market demand
- Use the provided market intelligence to ground your analysis
- Factor in depreciation rates typical for the product category
- Consider location-based price variations in India
- Provide realistic price ranges that reflect current market conditions
- Be conservative but fair in your estimates

Respond ONLY with a valid JSON object in this exact format:
{{
    "fair_price_range": "₹X,XXX - ₹Y,YYY",
    "reasoning": "Detailed explanation of your price analysis, referencing the market data and key factors considered"
}}

Do not include any text outside the JSON object."""),
            ("human", """Product Details: {product_details}

Market Intelligence: {market_context}

Please provide a price suggestion for this product.""")
        ])
    
    def _setup_agent_chain(self) -> None:
        if self.llm:
            self.agent_chain = (
                self.prompt_template 
                | self.llm 
                | StrOutputParser()
            )
        else:
            self.agent_chain = None
    
    def get_price_suggestion(self, product_record: pd.Series) -> Dict[str, Any]:
        if not self.agent_chain:
            return {"error": "LLM client not initialized. Please check your API key."}
        
        try:
            product_details = product_record.to_json()
            category = product_record['category']
            brand = product_record['brand']
            
            market_context = get_market_context(category, brand)
            
            response = self.agent_chain.invoke({
                "product_details": product_details,
                "market_context": market_context
            })
            
            return json.loads(response)
            
        except json.JSONDecodeError as e:
            return {
                "error": f"Failed to parse LLM response as JSON: {e}",
                "raw_response": response
            }
        except Exception as e:
            return {
                "error": f"Failed to get price suggestion: {e}",
                "raw_response": response if 'response' in locals() else None
            }
    
    def analyze_dataset(self, df: pd.DataFrame) -> pd.DataFrame:
        results = []
        
        for idx, row in df.iterrows():
            suggestion = self.get_price_suggestion(row)
            results.append(suggestion)
        
        result_df = df.copy()
        result_df['price_suggestion'] = [r.get('fair_price_range', 'N/A') for r in results]
        result_df['reasoning'] = [r.get('reasoning', r.get('error', 'N/A')) for r in results]
        
        return result_df


price_suggester = PriceSuggesterAgent()
