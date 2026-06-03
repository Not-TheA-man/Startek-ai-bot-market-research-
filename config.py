"""
Configuration module for Market Research AI Agent
"""
import os
from dotenv import load_dotenv

load_dotenv()


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b")


COMPANY_NAME = os.getenv("COMPANY_NAME", "Startek")
COMPANY_DESCRIPTION = "Market research and strategy agent focused on industry trends, competitive positioning, and strategic opportunities"
RESEARCH_FOCUS = os.getenv("RESEARCH_FOCUS", "Market Analysis, Industry Trends, Competitive Strategy")


MODEL_NAME = GROQ_MODEL
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.2))  # Lower temperature for more factual responses
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 8000))


LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

SEARCH_RESULTS_LIMIT = 10
OUTPUT_DIRECTORY = "reports"
