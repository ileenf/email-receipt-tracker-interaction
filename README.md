# email-receipt-tracker-interaction

An AI-powered FastAPI application that analyzes Square receipt emails to extract spending data and generate intelligent insights and recommendations to optimize budgeting and credit card points.

## Features

- **Receipt Data Extraction**: Uses OpenAI GPT-4 to extract structured data from Square receipt HTML emails
- **Spending Analysis**: Generates comprehensive spending summaries and category analysis
- **AI Insights**: Provides predictive budgeting insights and spending pattern analysis
- **Smart Recommendations**: Offers personalized financial recommendations based on spending behavior
- **RESTful API**: Clean FastAPI endpoints for easy integration

## Project Structure

```
square-receipt-analyzer/
├── main.py                 # FastAPI application with endpoints
├── llm_processor.py        # OpenAI API integration for data extraction
├── analyzer.py            # Business logic for spending analysis
├── requirements.txt        # Python dependencies
├── data/
│   └── mock_emails.json   # Sample Square receipt data
├── .env.example           # Environment variables template
└── README.md              # This file
```

## Setup

### 1. Install Dependencies

```bash
cd square-receipt-analyzer
pip install -r requirements.txt
```

### 2. Environment Configuration

Copy the environment template and add your OpenAI API key:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_openai_api_key_here
```

### 3. Run the Application

```bash
# Development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Or run directly
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

### Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints

#### `GET /`
Basic API information and version.

#### `GET /health`
Health check endpoint.

#### `POST /analyze-receipt`
Analyze a Square receipt and return spending insights.

**Request Body:**
```json
{
  "html_content": "<html>...receipt HTML...</html>",
  "email_subject": "Your receipt from Store Name",
  "sender": "receipts@squareup.com"
}
```

**Response:**
```json
{
  "merchant": "Store Name",
  "amount": 25.99,
  "date": "2024-01-15",
  "items": ["Item 1", "Item 2"],
  "category": "food",
  "spending_summary": {
    "total_amount": 25.99,
    "category": "food",
    "payment_method": "Card",
    "item_count": 2,
    "average_item_price": 12.995
  },
  "ai_insights": {
    "spending_trend": "Analysis of spending pattern",
    "budget_impact": "Monthly budget impact",
    "category_analysis": "Category spending analysis"
  },
  "recommendations": [
    "Consider meal planning to reduce food costs",
    "Look for bulk purchase opportunities"
  ]
}
```

#### `GET /mock-data`
Retrieve sample Square receipt data for testing.

## Usage Examples

### Using curl

```bash
# Analyze a receipt
curl -X POST "http://localhost:8000/analyze-receipt" \
  -H "Content-Type: application/json" \
  -d '{
    "html_content": "<html><body><div>Your receipt from Test Store</div></body></html>",
    "email_subject": "Your receipt from Test Store",
    "sender": "receipts@squareup.com"
  }'

# Get mock data
curl -X GET "http://localhost:8000/mock-data"
```

### Using Python requests

```python
import requests

# Analyze receipt
response = requests.post(
    "http://localhost:8000/analyze-receipt",
    json={
        "html_content": "<html>...receipt HTML...</html>",
        "email_subject": "Your receipt from Store",
        "sender": "receipts@squareup.com"
    }
)

analysis = response.json()
print(f"Merchant: {analysis['merchant']}")
print(f"Amount: ${analysis['amount']}")
print(f"Recommendations: {analysis['recommendations']}")
```

## Development

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Code Structure

- **`main.py`**: FastAPI application with route definitions and request/response models
- **`llm_processor.py`**: Handles all OpenAI API interactions for data extraction and insight generation
- **`analyzer.py`**: Business logic for combining extracted data with AI insights
- **`data/mock_emails.json`**: Sample Square receipt emails for testing

### Adding New Features

1. **New Analysis Types**: Add methods to `analyzer.py`
2. **New LLM Prompts**: Extend `llm_processor.py` with additional OpenAI interactions
3. **New Endpoints**: Add routes to `main.py`

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key (required) | - |
| `OPENAI_MODEL` | OpenAI model to use | `gpt-4` |
| `OPENAI_TEMPERATURE` | Model temperature | `0.1` |
| `API_HOST` | API host address | `0.0.0.0` |
| `API_PORT` | API port | `8000` |
| `LOG_LEVEL` | Logging level | `INFO` |

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Ensure your `.env` file contains a valid OpenAI API key
2. **Import Errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`
3. **JSON Parsing Errors**: The LLM responses are parsed as JSON - ensure the OpenAI model returns valid JSON

### Debug Mode

Run with debug logging:
```bash
LOG_LEVEL=DEBUG uvicorn main:app --reload
```

## License

MIT License - see LICENSE file for details.# Square Receipt Analyzer - Architecture

## Component Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        FastAPI Application                      │
│                           (main.py)                            │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      │ GET /analyze-receipt
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                ReceiptAnalyzer                                  │
│               (service/analyzer.py)                            │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ analyze_spending()                                    │   │
│  │ • Loads receipts json file                           │   │
│  │ • Calls LLMProcessor methods                         │   │
│  │ • Returns combined analysis                           │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      │ Calls LLMProcessor methods
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                 LLMProcessor                                    │
│              (client/llm_processor.py)                          │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ extract_receipt_data()                                  │   │
│  │ • Processes receipt JSON data                          │   │
│  │ • Returns structured data                              │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ generate_insights_summary()                            │   │
│  │ • Analyzes spending patterns                           │   │
│  │ • Returns spending insights                            │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ generate_budgeting_recommendations()                   │   │
│  │ • Creates predictive budgeting advice                 │   │
│  │ • Returns budget recommendations                      │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ generate_credit_card_recommendations()                 │   │
│  │ • Analyzes payment optimization                       │   │
│  │ • Returns credit card advice                          │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      │ Returns analysis results
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                    FastAPI Response                            │
│                                                                 │
│  {                                                             │
│    "analysis": {                                               │
│      "spending_summary": "...",                                 │
│      "budget_recommendations": "...",                          │
│      "credit_card_recommendations": "..."                      │
│    }                                                           │
│  }                                                             │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

```
JSON Receipts → ReceiptAnalyzer → LLMProcessor → Analysis Results
     ↓              ↓              ↓              ↓
  File Data    →  Orchestrates  →  AI Analysis  →  Combined Response
```

## Key Features

- **Langfuse Integration**: Observability and tracing for all LLM calls
- **Predictive Budgeting**: AI-powered spending predictions and recommendations
- **Credit Card Optimization**: Payment method optimization suggestions
- **Batch Processing**: Analyzes multiple receipts from JSON file

## Component Responsibilities

- **main.py**: FastAPI routes, single GET endpoint
- **ReceiptAnalyzer**: Orchestrates analysis workflow, loads data, combines results
- **LLMProcessor**: AI-powered analysis (data extraction, insights, recommendations)
- **Data Files**: JSON receipt data for batch analysis