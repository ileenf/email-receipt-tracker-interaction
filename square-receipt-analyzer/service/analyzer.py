from typing import Dict, Any, List
import json
from datetime import datetime, timedelta
from client.llm_processor import LLMProcessor
from langfuse import get_client


class ReceiptAnalyzer:
    def __init__(self):
        self.llm_processor = LLMProcessor()
    
    async def analyze_spending(self):
        """
        Analyze spending data and create comprehensive response
        """
        try:
            with open("data/expensive_receipts.json", "r") as f:
                extracted_data = json.load(f)

            receipt_data = await self.llm_processor.extract_receipt_data(extracted_data)
            summary = await self.llm_processor.generate_insights_summary(receipt_data)
            budget_recommendations = await self.llm_processor.generate_budgeting_recommendations(summary)
            credit_card_recommendations = await self.llm_processor.generate_credit_card_recommendations(receipt_data)

            langfuse = get_client()
            langfuse.flush()
            
            return self.get_response(summary, budget_recommendations, credit_card_recommendations)
            
        except Exception as e:
            raise Exception(f"Analysis failed: {str(e)}")

    
    def get_response(self, summary, budget_recommendations, credit_card_recommendations):
        """
        Combine all analysis results into final response
        """
        return {
            "spending_summary": summary,
            "budget_recommendations": budget_recommendations,
            "credit_card_recommendations": credit_card_recommendations
        }
    
 