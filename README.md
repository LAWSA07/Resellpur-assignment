# Resellpur AI Marketplace Agents

A smart AI system that helps with second-hand marketplace operations using two main agents: price suggestion and chat moderation.

![Demo Screenshot 1](public/1.png)

## What it does

**Price Suggestion Agent** - Analyzes your used products and suggests fair market prices
- Takes product details (brand, condition, age, location)
- Uses market intelligence data
- Gives you realistic price ranges with explanations

**Chat Moderation Agent** - Keeps marketplace conversations safe and clean
- Detects inappropriate messages
- Blocks spam and personal contact sharing
- Ensures platform safety

![Demo Screenshot 2](public/2.png)

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up your API key**
   - Get a Groq API key from [console.groq.com](https://console.groq.com)
   - Create a `.env` file:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

3. **Run the interactive demo**
   ```bash
   python main.py interactive
   ```

![Demo Screenshot 3](public/3.png)

## How to use

### Interactive Mode
```bash
python main.py interactive
```
Choose from the menu:
- Get price suggestions for your products
- Test chat message moderation
- Run quick demos

### API Server
```bash
python main.py api
```
Access the API at `http://localhost:8000` with full documentation at `/docs`

### Run Tests
```bash
python main.py test
```

![Demo Screenshot 4](public/4.png)

## Features

- **Smart Price Analysis** - AI-powered pricing using market data
- **Real-time Chat Moderation** - Instant message filtering
- **REST API** - Easy integration with other apps
- **Interactive Demo** - Try it out immediately
- **Comprehensive Testing** - Built-in test suite

## Tech Stack

- **AI**: Groq API with LangChain
- **Backend**: FastAPI with Python
- **Data**: Pandas for analysis

## Project Structure

```
resllpur/
├── agents/          # AI agents (price suggestion, chat moderation)
├── api/            # FastAPI server and models
├── data/           # Market intelligence and sample data
├── tests/          # Test suite
├── public/         # Demo screenshots
└── main.py         # Main entry point
```

## Getting Help

- Check the interactive demo first
- API documentation at `/docs` when server is running
- All commands support `--help` flag

Built for the Resellpur marketplace to make second-hand selling smarter and safer.