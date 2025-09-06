import argparse
import sys
import logging
from typing import Optional

from config import config
from agents import price_suggester, chat_moderator, llm_client
from api.main import run_server
from tests import run_agent_tests, test_api_endpoints
from data.sample_dataset import load_sample_dataset

logging.basicConfig(level=getattr(logging, config.LOG_LEVEL))
logger = logging.getLogger(__name__)


def validate_setup() -> bool:
    print("🔍 Validating application setup...")
    
    if not config.validate_config():
        print("❌ Configuration validation failed.")
        return False
    
    if not llm_client.is_available():
        print("❌ LLM client is not available.")
        return False
    
    print("✅ Application setup is valid.")
    return True


def demo_agents():
    print("🚀 Resellpur AI Agents - Demonstration")
    print("=" * 50)
    
    if not validate_setup():
        return
    
    print("\n1. 💰 Price Suggestion Agent Demo")
    print("-" * 30)
    
    df = load_sample_dataset()
    sample_product = df.iloc[0]
    
    print(f"Product: {sample_product['title']}")
    print(f"Asking Price: ₹{sample_product['asking_price']:,}")
    
    suggestion = price_suggester.get_price_suggestion(sample_product)
    
    if "error" in suggestion:
        print(f"❌ Error: {suggestion['error']}")
    else:
        print(f"✅ Suggested Price: {suggestion.get('fair_price_range', 'N/A')}")
        print(f"Reasoning: {suggestion.get('reasoning', 'N/A')}")
    
    print("\n2. 🛡️ Chat Moderation Agent Demo")
    print("-" * 30)
    
    test_messages = [
        "Is this still available?",
        "You are a moron.",
        "Call me on 9876543210"
    ]
    
    for message in test_messages:
        print(f"\nMessage: '{message}'")
        result = chat_moderator.moderate_message(message)
        
        if "error" in result:
            print(f"❌ Error: {result['error']}")
        else:
            print(f"✅ Status: {result.get('status', 'N/A')}")
            print(f"Reason: {result.get('reason', 'N/A')}")


def run_tests():
    print("🧪 Running Resellpur AI Agents Test Suite")
    print("=" * 50)
    
    if not validate_setup():
        return
    
    print("\nRunning Agent Tests...")
    agent_results = run_agent_tests()
    
    print("\n✅ Test suite completed!")


def run_api_server(host: Optional[str] = None, port: Optional[int] = None):
    print("🌐 Starting Resellpur AI Agents API Server")
    print("=" * 50)
    
    if not validate_setup():
        return
    
    run_server(host, port)




def test_api(api_url: str = "http://localhost:8000"):
    print(f"🔬 Testing API at: {api_url}")
    print("=" * 50)
    
    results = test_api_endpoints(api_url)
    
    if "error" in results:
        print(f"❌ API test failed: {results['error']}")
    else:
        print("✅ API tests completed!")


def run_interactive():
    from interactive_demo import main as interactive_main
    interactive_main()


def main():
    parser = argparse.ArgumentParser(
        description="Resellpur AI Marketplace Agents - AI-powered price suggestion and chat moderation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py interactive             # Run interactive demo (real-time user input)
  python main.py demo                    # Run agent demonstration with sample data
  python main.py test                    # Run comprehensive test suite
  python main.py api                     # Start API server
  python main.py test-api                # Test API endpoints
  python main.py test-api --url http://example.com  # Test specific API URL
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    subparsers.add_parser('interactive', help='Run interactive demo with real-time user input')
    subparsers.add_parser('demo', help='Run agent demonstration with sample data')
    subparsers.add_parser('test', help='Run comprehensive test suite')
    
    api_parser = subparsers.add_parser('api', help='Start API server')
    api_parser.add_argument('--host', help='Server host (default: 0.0.0.0)')
    api_parser.add_argument('--port', type=int, help='Server port (default: 8000)')
    
    test_api_parser = subparsers.add_parser('test-api', help='Test API endpoints')
    test_api_parser.add_argument('--url', default='http://localhost:8000', help='API base URL (default: http://localhost:8000)')
    
    args = parser.parse_args()
    
    if not args.command:
        print("🚀 Welcome to Resellpur AI Marketplace Agents!")
        print("Starting interactive mode...")
        run_interactive()
        return
    
    try:
        if args.command == 'interactive':
            run_interactive()
        elif args.command == 'demo':
            demo_agents()
        elif args.command == 'test':
            run_tests()
        elif args.command == 'api':
            run_api_server(args.host, args.port)
        elif args.command == 'test-api':
            test_api(args.url)
        else:
            parser.print_help()
            
    except KeyboardInterrupt:
        print("\n\n👋 Operation cancelled by user.")
    except Exception as e:
        logger.error(f"Application error: {e}")
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()