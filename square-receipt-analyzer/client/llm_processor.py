from openai import OpenAI
import os
from typing import Dict, Any, List
import json
from datetime import datetime
from dotenv import load_dotenv
from langfuse import observe

load_dotenv()

class LLMProcessor:
    def __init__(self):
        self.client = OpenAI()
        
    
    @observe
    async def extract_receipt_data(self, receipt_data):
        prompt = f"""
        Here is a week's worth of receipts in JSON format ranging from restaurants purchases to retail stores.

        {receipt_data}
        
        Please extract and return a JSON object with this format:
        {{
            "merchant": "business name",
            "amount": 0.00,
            "date": "YYYY-MM-DD",
            "items": ["item1", "item2", ...],
            "category": "food,retail,services,travel,etc",
            "payment_method": "card,cash,etc",
            "location": "store location if available"
        }}
        
        Return only valid JSON, no additional text.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert at extracting structured data from receipt emails."},
                    {"role": "user", "content": prompt},
                ],
            )
            
            data = response.choices[0].message.content.strip()
            return data
            
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")
    
    @observe
    async def generate_insights_summary(self, extracted_data):
        prompt = f"""
        Analyze this receipt and provide a summary of the spending insights and patterns. Phrase it in second person, like your talking to a person.
        
        Receipt Data: {extracted_data}
        
        Provide insights in JSON format:
        {{
            "spending_trend": "analysis of spending pattern",
            "category_analysis": "spending in this category vs others",
            "frequency_analysis": "how often this type of purchase occurs. analyze on a category level"
        }}
        
        Return only valid JSON, no additional text.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a financial advisor who is a professional in analyzing spending and expenses."},
                    {"role": "user", "content": prompt}
                ],
            )
            
            summary = response.choices[0].message.content.strip()
            return summary

        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")
    
    @observe
    async def generate_budgeting_recommendations(self, spending_insights_summary):
        prompt = f"""
        Based on the provided summary of a person's spending insights and patterns for the past week provide actionable recommendations on Predictive Budgeting.

        Some examples of predictive budgeting recommendations are:
        1. At your current pace, you'll spend $340 on food this month vs your usual $280
        2. If you skip your daily morning coffee run, you'd save $67/month
        3. SOMA lunch spots cost 40% more than Mission District options. Switching locations 2x/week saves $85/month
        4. I've noticed you have been eating out at restaurants for most of your work evenings. Consider taking some food togo from the office to save costs.
        
        Receipt: {spending_insights_summary}
        
        Provide insights in JSON format:
        {{
            "recommendations": [recommendation1, recommendation2, .....]
        }}
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a financial advisor providing actionable recommendations. Return only valid JSON array."},
                    {"role": "user", "content": prompt}
                ],
            )
            
            recommendations = response.choices[0].message.content.strip()
            return recommendations
            
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")

    @observe
    async def generate_credit_card_recommendations(self, receipt_data):
        prompt = f"""
        Analyze the user's recent transactions and provide actionable recommendations which credit card they should have used instead to maximize rewards/cashback. 
        Also analyze if there was a credit card offer or reward that could have been used for certain purchases with an account. 

        Receipt spending data: {receipt_data}
        Some examples are: 
        1. You used Visa (1.5% back) at Blue Bottle Coffee for $10.64, but your Chase Sapphire gives 3x points on dining - you missed $0.21 in rewards.
        2. Your $52 grocery purchase on the basic card should have used Amex Blue Cash (6% back) to earn $2.73 more.
        3. You bought items from Calvin Klein with your Amex card, but your Chase card has a 10% cash back offer for online purchases from Calvin Klein along with other retail options.
           Consider using your Chase for online shopping in the future. 

        Focus on the top 3-5 optimization opportunities with the highest dollar impact and provide the total weekly missed rewards amount.

        Provide insights in JSON format:
        {{
            "recommendations": [recommendation1, recommendation2, .....]
        }}
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a financial advisor providing actionable recommendations. Return only valid JSON array."},
                    {"role": "user", "content": prompt}
                ],
            )
            
            recommendations = response.choices[0].message.content.strip()
            return recommendations
            
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")