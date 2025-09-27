from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import json
from service.analyzer import ReceiptAnalyzer

app = FastAPI(
    title="Square Receipt Analyzer",
    description="AI-powered receipt analysis and spending insights",
    version="1.0.0"
)

analyzer = ReceiptAnalyzer()

class ReceiptData(BaseModel):
    html_content: str
    email_subject: str = None
    sender: str = None

class SpendingAnalysis(BaseModel):
    merchant: str
    amount: float
    date: str
    items: List[str]
    category: str
    spending_summary: Dict[str, Any]
    ai_insights: Dict[str, Any]
    recommendations: List[str]

@app.get("/")
async def root():
    return {"message": "Square Receipt Analyzer API", "version": "1.0.0"}

@app.get("/analyze-receipt")
async def analyze_receipt():
    response = await analyzer.analyze_spending()
    return {"analysis": response}
        

@app.get("/mock-data")
async def get_mock_data():
    """
    Get mock Square receipt data for testing
    """
    try:
        with open("data/mock_emails.json", "r") as f:
            mock_data = json.load(f)
        return mock_data
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Mock data file not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)