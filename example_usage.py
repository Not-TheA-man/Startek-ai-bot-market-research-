"""
Example usage of Market Research AI Agent
"""
from main import MarketResearchAgent


def example_bpo_market_research():
    """Example: BPO market research"""
    print("\n" + "="*70)
    print("EXAMPLE 1: BPO Industry Market Research")
    print("="*70 + "\n")
    
    agent = MarketResearchAgent()
    
    query = """
    Conduct comprehensive market research on the BPO industry for 2026.
    Focus on:
    1. Current market size and growth trends
    2. Major competitors and their market share
    3. Emerging technologies in BPO
    4. Geographic market opportunities
    5. Strategic recommendations for Startek
    """
    
    print(f"Query: {query}\n")
    result = agent.research(query)
    print(f"Result:\n{result}\n")


def example_competitor_analysis():
    """Example: Competitor analysis"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Competitor Analysis")
    print("="*70 + "\n")
    
    agent = MarketResearchAgent()
    
    query = """
    Analyze top competitors in the BPO space. 
    Provide insights on their:
    - Market position
    - Service offerings
    - Pricing strategies
    - Technological capabilities
    - Growth trajectory
    """
    
    print(f"Query: {query}\n")
    result = agent.research(query)
    print(f"Result:\n{result}\n")


def example_market_trends():
    """Example: Market trends analysis"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Market Trends Analysis")
    print("="*70 + "\n")
    
    agent = MarketResearchAgent()
    
    query = """
    What are the latest trends in the BPO and customer service industry?
    Include:
    - AI and automation adoption
    - Work-from-home impact
    - Customer experience trends
    - Regulatory changes
    - Investment opportunities
    """
    
    print(f"Query: {query}\n")
    result = agent.research(query)
    print(f"Result:\n{result}\n")


def example_strategic_insights():
    """Example: Strategic insights for business growth"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Strategic Growth Opportunities")
    print("="*70 + "\n")
    
    agent = MarketResearchAgent()
    
    query = """
    Based on current market conditions, what are the best strategic opportunities 
    for Startek to grow in the BPO market?
    
    Consider:
    - Market gaps
    - Technology adoption
    - Partnerships
    - Geographic expansion
    - Service diversification
    """
    
    print(f"Query: {query}\n")
    result = agent.research(query)
    print(f"Result:\n{result}\n")


def example_market_entry():
    """Example: Market entry analysis"""
    print("\n" + "="*70)
    print("EXAMPLE 5: New Market Entry Analysis")
    print("="*70 + "\n")
    
    agent = MarketResearchAgent()
    
    query = """
    If Startek wants to enter the Healthcare BPO market segment, 
    what market research should we conduct?
    
    Provide analysis on:
    - Market size and growth
    - Regulatory requirements
    - Key competitors
    - Customer requirements
    - Entry strategy recommendations
    """
    
    print(f"Query: {query}\n")
    result = agent.research(query)
    print(f"Result:\n{result}\n")


if __name__ == "__main__":
    print("\n" + "🚀 "*20)
    print("MARKET RESEARCH AI AGENT - USAGE EXAMPLES")
    print("🚀 "*20)
    
    
    print("\nTo run examples, uncomment the function calls in example_usage.py")
    print("Or import and run them manually:")
    print("  from example_usage import example_bpo_market_research")
    print("  example_bpo_market_research()")
