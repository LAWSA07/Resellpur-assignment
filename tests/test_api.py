"""
API testing utilities for the Resellpur AI Agents API.
Tests the FastAPI endpoints for functionality and response validation.
"""

import requests
import json
import time
from typing import Dict, Any, Optional

class APITester:
    """Test suite for the FastAPI endpoints."""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
    
    def test_health_endpoint(self) -> Dict[str, Any]:
        """Test the health check endpoint."""
        print("Testing Health Endpoint...")
        
        try:
            response = self.session.get(f"{self.base_url}/health")
            response.raise_for_status()
            
            data = response.json()
            print(f"✅ Health check passed: {data['status']}")
            print(f"   LLM Available: {data['llm_available']}")
            
            return {
                'status': 'success',
                'data': data,
                'response_time': response.elapsed.total_seconds()
            }
            
        except Exception as e:
            print(f"❌ Health check failed: {e}")
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def test_negotiate_endpoint(self, test_cases: Optional[list] = None) -> Dict[str, Any]:
        """Test the price negotiation endpoint."""
        print("\nTesting Negotiate Endpoint...")
        
        if test_cases is None:
            test_cases = [
                {
                    "title": "iPhone 12",
                    "category": "Mobile",
                    "brand": "Apple",
                    "condition": "Good",
                    "age_months": 24,
                    "asking_price": 35000,
                    "location": "Mumbai"
                },
                {
                    "title": "MacBook Air 2020",
                    "category": "Laptop",
                    "brand": "Apple",
                    "condition": "Good",
                    "age_months": 30,
                    "asking_price": 55000,
                    "location": "Mumbai"
                }
            ]
        
        results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\nTest Case {i}: {test_case['title']}")
            
            try:
                response = self.session.post(
                    f"{self.base_url}/negotiate",
                    json=test_case,
                    headers={"Content-Type": "application/json"}
                )
                response.raise_for_status()
                
                data = response.json()
                
                if 'error' in data and data['error']:
                    print(f"❌ Error: {data['error']}")
                else:
                    print(f"✅ Suggested: {data.get('fair_price_range', 'N/A')}")
                    print(f"   Reasoning: {data.get('reasoning', 'N/A')[:100]}...")
                
                results.append({
                    'test_case': test_case,
                    'status': 'success',
                    'data': data,
                    'response_time': response.elapsed.total_seconds()
                })
                
            except Exception as e:
                print(f"❌ Request failed: {e}")
                results.append({
                    'test_case': test_case,
                    'status': 'error',
                    'error': str(e)
                })
        
        return {
            'endpoint': 'negotiate',
            'results': results,
            'success_count': len([r for r in results if r['status'] == 'success']),
            'total_count': len(results)
        }
    
    def test_moderate_endpoint(self, test_cases: Optional[list] = None) -> Dict[str, Any]:
        """Test the chat moderation endpoint."""
        print("\nTesting Moderate Endpoint...")
        
        if test_cases is None:
            test_cases = [
                {"message": "Is this still available?"},
                {"message": "You are a moron."},
                {"message": "Call me on 9876543210"},
                {"message": "Check out my website at www.spam.com"},
                {"message": "Would you accept 25000?"}
            ]
        
        results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\nTest Case {i}: '{test_case['message']}'")
            
            try:
                response = self.session.post(
                    f"{self.base_url}/moderate",
                    json=test_case,
                    headers={"Content-Type": "application/json"}
                )
                response.raise_for_status()
                
                data = response.json()
                
                if 'error' in data and data['error']:
                    print(f"❌ Error: {data['error']}")
                else:
                    print(f"✅ Status: {data.get('status', 'N/A')}")
                    print(f"   Reason: {data.get('reason', 'N/A')}")
                
                results.append({
                    'test_case': test_case,
                    'status': 'success',
                    'data': data,
                    'response_time': response.elapsed.total_seconds()
                })
                
            except Exception as e:
                print(f"❌ Request failed: {e}")
                results.append({
                    'test_case': test_case,
                    'status': 'error',
                    'error': str(e)
                })
        
        return {
            'endpoint': 'moderate',
            'results': results,
            'success_count': len([r for r in results if r['status'] == 'success']),
            'total_count': len(results)
        }
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all API tests."""
        print("Resellpur AI Agents API - Test Suite")
        print("=" * 50)
        print(f"Testing API at: {self.base_url}")
        
        # Test health endpoint
        health_result = self.test_health_endpoint()
        
        # Test negotiate endpoint
        negotiate_result = self.test_negotiate_endpoint()
        
        # Test moderate endpoint
        moderate_result = self.test_moderate_endpoint()
        
        # Summary
        print(f"\n\nAPI Test Summary:")
        print("=" * 30)
        print(f"Health Check: {'✅ Passed' if health_result['status'] == 'success' else '❌ Failed'}")
        print(f"Negotiate Endpoint: {negotiate_result['success_count']}/{negotiate_result['total_count']} successful")
        print(f"Moderate Endpoint: {moderate_result['success_count']}/{moderate_result['total_count']} successful")
        
        return {
            'health': health_result,
            'negotiate': negotiate_result,
            'moderate': moderate_result
        }
    
    def wait_for_server(self, timeout: int = 30) -> bool:
        """
        Wait for the server to become available.
        
        Args:
            timeout: Maximum time to wait in seconds
            
        Returns:
            True if server is available, False otherwise
        """
        print(f"Waiting for server at {self.base_url}...")
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                response = self.session.get(f"{self.base_url}/health", timeout=5)
                if response.status_code == 200:
                    print("✅ Server is available!")
                    return True
            except:
                pass
            
            time.sleep(2)
        
        print("❌ Server did not become available within timeout")
        return False

def test_api_endpoints(base_url: str = "http://localhost:8000", wait_for_server: bool = True):
    """
    Test the API endpoints.
    
    Args:
        base_url: Base URL of the API
        wait_for_server: Whether to wait for server to become available
        
    Returns:
        Test results dictionary
    """
    tester = APITester(base_url)
    
    if wait_for_server:
        if not tester.wait_for_server():
            return {"error": "Server not available"}
    
    return tester.run_all_tests()

if __name__ == "__main__":
    results = test_api_endpoints()
