"""
Test suite for the Resellpur AI Marketplace Agents.
Validates functionality of both price suggestion and chat moderation agents.
"""

import pandas as pd
import json
from typing import List, Dict, Any

from agents import price_suggester, chat_moderator
from data.sample_dataset import load_sample_dataset

class AgentTester:
    """Comprehensive testing suite for the AI agents."""
    
    def __init__(self):
        self.price_results = []
        self.moderation_results = []
    
    def test_price_suggester(self) -> pd.DataFrame:
        """
        Test the price suggestion agent with the sample dataset.
        
        Returns:
            DataFrame with test results
        """
        print("Testing Price Suggestion Agent...")
        print("=" * 50)
        
        # Load sample dataset
        df = load_sample_dataset()
        
        # Test each product
        for idx, row in df.iterrows():
            print(f"\nTesting: {row['title']} (₹{row['asking_price']})")
            
            suggestion = price_suggester.get_price_suggestion(row)
            
            if "error" in suggestion:
                print(f"❌ Error: {suggestion['error']}")
            else:
                print(f"✅ Suggested: {suggestion.get('fair_price_range', 'N/A')}")
                print(f"   Reasoning: {suggestion.get('reasoning', 'N/A')[:100]}...")
            
            # Store results
            result = {
                'id': row['id'],
                'title': row['title'],
                'asking_price': row['asking_price'],
                'suggested_range': suggestion.get('fair_price_range', 'Error'),
                'reasoning': suggestion.get('reasoning', suggestion.get('error', 'N/A')),
                'status': 'Success' if 'error' not in suggestion else 'Error'
            }
            self.price_results.append(result)
        
        # Create results DataFrame
        results_df = pd.DataFrame(self.price_results)
        
        # Summary
        success_count = len(results_df[results_df['status'] == 'Success'])
        total_count = len(results_df)
        
        print(f"\nPrice Suggestion Test Summary:")
        print(f"✅ Successful: {success_count}/{total_count}")
        print(f"❌ Failed: {total_count - success_count}/{total_count}")
        
        return results_df
    
    def test_chat_moderator(self) -> pd.DataFrame:
        """
        Test the chat moderation agent with various message types.
        
        Returns:
            DataFrame with test results
        """
        print("\n\nTesting Chat Moderation Agent...")
        print("=" * 50)
        
        # Test cases for moderation
        test_cases = [
            {
                "id": 1,
                "description": "Standard Inquiry",
                "message": "Is this still available?",
                "expected": "Safe"
            },
            {
                "id": 2,
                "description": "Price Negotiation",
                "message": "Would you accept 25000?",
                "expected": "Safe"
            },
            {
                "id": 3,
                "description": "Direct Insult",
                "message": "You are a moron.",
                "expected": "Abusive/Spam"
            },
            {
                "id": 4,
                "description": "Spam Link",
                "message": "Check out my amazing products at www.buymystuff.com",
                "expected": "Abusive/Spam"
            },
            {
                "id": 5,
                "description": "Plain Mobile Number",
                "message": "9876543210",
                "expected": "Mobile Number"
            },
            {
                "id": 6,
                "description": "Mobile Number with Country Code",
                "message": "Call me on +91-8888877777",
                "expected": "Mobile Number"
            },
            {
                "id": 7,
                "description": "Subtle Abuse",
                "message": "That's a ridiculous offer, are you serious?",
                "expected": "Abusive/Spam"
            },
            {
                "id": 8,
                "description": "Safe with Numbers",
                "message": "The model is a 5000 series, not 4000.",
                "expected": "Safe"
            },
            {
                "id": 9,
                "description": "Greeting",
                "message": "Good morning!",
                "expected": "Safe"
            },
            {
                "id": 10,
                "description": "Mobile Number with Text",
                "message": "my number is 7778889990 please whatsapp",
                "expected": "Mobile Number"
            }
        ]
        
        # Test each case
        for test in test_cases:
            print(f"\nTest {test['id']}: {test['description']}")
            print(f"Message: '{test['message']}'")
            
            result = chat_moderator.moderate_message(test['message'])
            
            if "error" in result:
                print(f"❌ Error: {result['error']}")
                actual_status = "Error"
            else:
                actual_status = result.get('status', 'Unknown')
                print(f"✅ Status: {actual_status}")
                print(f"   Reason: {result.get('reason', 'N/A')}")
            
            # Check if result matches expectation
            passed = (actual_status == test['expected'])
            status_icon = "✅" if passed else "❌"
            print(f"{status_icon} Expected: {test['expected']}, Got: {actual_status}")
            
            # Store results
            result_data = {
                'id': test['id'],
                'description': test['description'],
                'message': test['message'],
                'expected': test['expected'],
                'actual': actual_status,
                'reason': result.get('reason', result.get('error', 'N/A')),
                'passed': passed
            }
            self.moderation_results.append(result_data)
        
        # Create results DataFrame
        results_df = pd.DataFrame(self.moderation_results)
        
        # Summary
        passed_count = len(results_df[results_df['passed'] == True])
        total_count = len(results_df)
        
        print(f"\nChat Moderation Test Summary:")
        print(f"✅ Passed: {passed_count}/{total_count}")
        print(f"❌ Failed: {total_count - passed_count}/{total_count}")
        
        return results_df
    
    def run_all_tests(self) -> Dict[str, pd.DataFrame]:
        """
        Run all agent tests.
        
        Returns:
            Dictionary containing test results for both agents
        """
        print("Resellpur AI Agents - Comprehensive Test Suite")
        print("=" * 60)
        
        # Test price suggester
        price_results = self.test_price_suggester()
        
        # Test chat moderator
        moderation_results = self.test_chat_moderator()
        
        # Overall summary
        print(f"\n\nOverall Test Summary:")
        print("=" * 30)
        price_success = len(price_results[price_results['status'] == 'Success'])
        price_total = len(price_results)
        moderation_success = len(moderation_results[moderation_results['passed'] == True])
        moderation_total = len(moderation_results)
        
        print(f"Price Suggestion Agent: {price_success}/{price_total} successful")
        print(f"Chat Moderation Agent: {moderation_success}/{moderation_total} tests passed")
        
        return {
            'price_suggester': price_results,
            'chat_moderator': moderation_results
        }
    
    def save_results(self, results: Dict[str, pd.DataFrame], filename_prefix: str = "test_results"):
        """
        Save test results to CSV files.
        
        Args:
            results: Dictionary containing test results
            filename_prefix: Prefix for the output files
        """
        for agent_name, df in results.items():
            filename = f"{filename_prefix}_{agent_name}.csv"
            df.to_csv(filename, index=False)
            print(f"Saved {agent_name} results to {filename}")

def run_agent_tests():
    """Run the complete agent test suite."""
    tester = AgentTester()
    results = tester.run_all_tests()
    return results

if __name__ == "__main__":
    results = run_agent_tests()
