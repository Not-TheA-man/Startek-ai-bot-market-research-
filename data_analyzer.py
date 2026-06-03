"""
Data Analysis Tool for Market Research Agent
"""
import logging
from typing import List, Dict, Any
import json

logger = logging.getLogger(__name__)


class DataAnalyzer:
    """Tool for analyzing market research data"""

    def __init__(self):
        self.analysis_cache = {}

    def analyze_market_opportunity(self, market_data: str, metrics: List[str] = None) -> str:
        """
        Analyze market opportunity based on provided data
        
        Args:
            market_data: Market information to analyze
            metrics: Specific metrics to focus on
            
        Returns:
            Analysis summary
        """
        if metrics is None:
            metrics = ["growth_rate", "market_size", "competition", "trends"]
        
        analysis = f"""
MARKET ANALYSIS REPORT
{'='*50}

Raw Data Summary:
{market_data[:500]}...

Key Metrics Being Analyzed:
"""
        for metric in metrics:
            analysis += f"  - {metric.replace('_', ' ').title()}\n"
        
        analysis += """
Recommended Analysis Focus:
  1. Growth Potential: Identify high-growth segments
  2. Competitive Landscape: Understand competitors
  3. Market Entry Strategy: Best approach for entry
  4. Revenue Opportunities: Potential revenue streams
  5. Risk Assessment: Key risks to monitor
"""
        return analysis

    def analyze_competitive_landscape(self, competitors: List[str]) -> str:
        """
        Analyze competitive landscape
        
        Args:
            competitors: List of competitors to analyze
            
        Returns:
            Competitive analysis
        """
        analysis = f"""
COMPETITIVE LANDSCAPE ANALYSIS
{'='*50}

Competitors Analyzed: {len(competitors)}
{json.dumps(competitors, indent=2)}

Analysis Framework:
  1. Market Share Distribution
  2. Pricing Strategy Comparison
  3. Service/Product Differentiation
  4. Customer Base & Loyalty
  5. Technology & Innovation
  6. Strengths & Weaknesses
  7. Opportunities & Threats

Recommendation: Conduct detailed SWOT analysis for each competitor
to identify market gaps and opportunities.
"""
        return analysis

    def identify_trends(self, industry: str, data_points: List[str]) -> str:
        """
        Identify trends in the market
        
        Args:
            industry: Industry to analyze
            data_points: Data points to trend analysis
            
        Returns:
            Trend analysis
        """
        analysis = f"""
TREND ANALYSIS FOR {industry.upper()}
{'='*50}

Data Points Analyzed: {len(data_points)}

Identified Trends:
"""
        for i, point in enumerate(data_points, 1):
            analysis += f"  {i}. {point}\n"
        
        analysis += """
Trend Impact Assessment:
  - Short-term (0-6 months): Monitor for immediate action items
  - Mid-term (6-18 months): Strategic planning required
  - Long-term (18+ months): Future positioning opportunities

Next Steps:
  1. Validate trends through primary research
  2. Assess impact on current business operations
  3. Develop response strategy
"""
        return analysis

    def generate_insights(self, analysis_data: Dict[str, Any]) -> str:
        """
        Generate actionable insights from analysis
        
        Args:
            analysis_data: Analyzed data
            
        Returns:
            Insights and recommendations
        """
        insights = f"""
KEY INSIGHTS & RECOMMENDATIONS
{'='*50}

Data Summary:
{json.dumps(analysis_data, indent=2, default=str)[:300]}...

Strategic Insights:
  1. Market Positioning: Consider unique value proposition
  2. Growth Opportunities: Focus on high-potential segments
  3. Operational Efficiency: Leverage industry best practices
  4. Innovation Areas: Emerging technologies to explore
  5. Partnership Potential: Strategic alliance opportunities

Recommended Actions:
  - Develop market entry strategy
  - Build competitive advantage
  - Establish partnerships
  - Invest in R&D
  - Monitor market changes
"""
        return insights

    def generate_business_insight(self, query: str) -> str:
        """
        Generate a local fallback business insight for the query.

        Args:
            query: User research question

        Returns:
            A plain-text analysis summary.
        """
        q = query.lower()
        if 'competitor' in q or 'competitive landscape' in q:
            return (
                "Competitive Landscape Summary:\n"
                "Competitive positioning is shaped by execution, differentiation, and customer relevance. "
                "Leading companies win by aligning offerings with customer needs, technology, and service.\n\n"
                "Recommendations:\n"
                "  - Clarify your unique value proposition and focus on what competitors cannot replicate.\n"
                "  - Monitor pricing, product features, and customer sentiment closely.\n"
                "  - Invest in operational agility and faster response to market shifts.\n"
            )
        if 'market size' in q or 'forecast' in q or 'growth' in q:
            return (
                "Market Size and Growth Summary:\n"
                "The relevant market is shaped by changing customer demand, technology adoption, and competitive dynamics. "
                "Growth is driven by factors such as digital transformation, demographic shifts, and regulatory change.\n\n"
                "Key drivers:\n"
                "  - New customer segments and use cases emerging from market disruption.\n"
                "  - Technology-enabled scale and efficiency improvements.\n"
                "  - Strategic partnerships and distribution expansion.\n"
            )
        return (
            "MARKET RESEARCH REPORT:\n"
            "======================\n\n"
            "Executive Summary:\n"
            "This report should describe market trends, competitive position, and strategic opportunities based on the most recent information available.\n\n"
            "Market Trends:\n"
            "Identify the most important demand and supply trends affecting the industry, including digital disruption, customer behavior, and technology adoption.\n\n"
            "Competitive Positioning:\n"
            "Summarize how competitors are positioned, highlighting differentiation opportunities, strengths, and weaknesses.\n\n"
            "Strategic Opportunities:\n"
            "List key areas for growth or competitive advantage, such as new segments, partnerships, or capability investments.\n\n"
            "Risks and Challenges:\n"
            "Outline the main risks that could affect performance, including market volatility, regulatory change, or execution risk.\n\n"
            "Recommendations:\n"
            "Provide high-level actions to improve market position and capture growth.\n"
        )

    def _infer_sector(self, query: str) -> str:
        q = query.lower()
        if 'bpo' in q or 'outsourcing' in q or 'customer service' in q:
            return 'BPO sector'
        if 'renewable' in q or 'energy' in q:
            return 'renewable energy market'
        if 'healthcare' in q or 'medical' in q:
            return 'healthcare market'
        if 'software' in q or 'saas' in q or 'cloud' in q:
            return 'software market'
        if 'financial' in q or 'fintech' in q or 'bank' in q:
            return 'financial services market'
        if 'manufacturing' in q or 'industrial' in q:
            return 'manufacturing market'
        if 'retail' in q or 'ecommerce' in q:
            return 'retail market'
        return 'market'

    def _infer_focus(self, query: str) -> str:
        q = query.lower()
        if 'competitive' in q or 'competitor' in q or 'market share' in q:
            return 'competitive positioning and market differentiation'
        if 'entry' in q or 'enter' in q or 'new market' in q:
            return 'market entry strategy and growth opportunities'
        if 'growth' in q or 'forecast' in q or 'market size' in q:
            return 'growth outlook and demand drivers'
        if 'trends' in q or 'trend' in q or 'demand' in q:
            return 'market trends and emerging demand signals'
        return 'market opportunity and strategic direction'

    def _build_report_bullets(self, query: str, search_summary: str) -> dict:
        q = query.lower()
        summary = (search_summary or '').lower()

        trends = []
        if 'growth' in summary or 'forecast' in summary or 'cagr' in summary:
            trends.append('Growth projections are a leading signal, showing rising demand and investor focus.')
        if 'technology' in summary or 'digital' in summary or 'automation' in summary:
            trends.append('Technology and digital transformation are driving the pace of change across the sector.')
        if 'customer' in summary or 'demand' in summary or 'experience' in summary:
            trends.append('Shifting customer demand and service expectations are reshaping market requirements.')
        if 'sustainability' in summary or 'green' in summary or 'esg' in summary:
            trends.append('Sustainability and ESG considerations are increasingly important for long-term market positioning.')
        if 'renewable' in q or 'energy' in q:
            trends.append('Policy incentives, corporate decarbonization commitments, and grid modernization are accelerating renewable energy demand.')
            trends.append('Project economics are increasingly determined by technology cost curves and interconnection availability.')
            trends.append('Renewable energy demand is accelerating as governments and corporations commit to decarbonization and clean power targets.')
        if not trends:
            trends.append('Market trends are evolving rapidly, with companies recalibrating strategy around growth, efficiency, and differentiation.')

        positioning = []
        if 'competitor' in summary or 'company' in summary or 'player' in summary:
            positioning.append('Competitive position is shaped by innovation, service quality, and the ability to deliver differentiated value at scale.')
        else:
            positioning.append('Key players are expected to compete on customer experience, pricing, and operational efficiency.')
        if 'renewable' in q or 'energy' in q:
            positioning.append('In renewable energy, leading companies differentiate through project delivery capability, cost-effective technology, and strong regulatory partnerships.')

        opportunities = []
        if 'electric' in q or 'ev' in q:
            opportunities.append('Accelerate investment in charging infrastructure and integrated services for electric vehicle ecosystems.')
        if 'cloud' in q or 'software' in q or 'saas' in q:
            opportunities.append('Expand platform capabilities and focus on seamless integration with customer workflows.')
        if 'healthcare' in q:
            opportunities.append('Target specialized services that address regulatory compliance and patient experience needs.')
        if 'renewable' in q or 'energy' in q:
            opportunities.append('Invest in adjacent clean energy offerings such as storage, grid services, and corporate renewables.')
            opportunities.append('Position around energy transition financing, policy incentives, and sustainability reporting.')
        if 'bpo' in q:
            opportunities.append('Leverage digital automation, analytics, and human-centric service design to differentiate BPO offerings.')
        if 'renewable' in q or 'energy' in q:
            opportunities.append('Develop differentiated offerings around project financing, asset optimization, and energy transition advisory services.')
            opportunities.append('Target growth in storage, distributed energy resources, and corporate renewable power purchase agreements.')
        if not opportunities:
            opportunities.append('Explore adjacent segments or unmet customer needs identified through market momentum.')
            opportunities.append('Strengthen digital capabilities and partner to accelerate growth.')
            opportunities.append('Focus on areas where competitors appear underinvested, such as customer experience or operational agility.')

        risks = [
            'Market volatility and regulatory changes can affect timing and execution of strategic initiatives.',
            'Competitor response and pricing pressure may limit upside if differentiation is not clearly articulated.',
            'Execution risk increases when capabilities and resources are not aligned with strategic priorities.',
        ]
        if 'renewable' in q or 'energy' in q:
            risks.append('Permitting, grid access, and policy shifts are material risks for renewable project pipelines.')
            risks.append('Capital intensity and supply chain constraints can slow deployment and compress returns.')

        recommendations = [
            'Develop a clear strategic narrative for the sector that aligns with the strongest market trends.',
            'Prioritize one or two differentiated growth opportunities and validate them with rapid market feedback.',
            'Monitor competitor moves closely and adjust positioning to maintain a distinct value proposition.',
            'Invest in operational agility to capture market shifts more quickly than competitors.',
        ]
        if 'renewable' in q or 'energy' in q:
            recommendations.append('Build stronger strategic partnerships with utilities, developers, and corporate buyers to secure market access.')
            recommendations.append('Focus on project economics, technology differentiation, and regulatory engagement to maintain competitive advantage.')

        # Add KPIs and roadmap placeholders to enrich reports
        kpis = []
        roadmap = {'90_days': [], '180_days': [], '365_days': []}

        # Sector-aware KPI defaults and roadmaps
        if 'renewable' in q or 'energy' in q:
            kpis = ['Installed capacity (MW)', 'LCOE (USD/MWh)', 'Pipeline MW', 'PPA signed (MW)']
            roadmap['90_days'].append('Validate and prioritize project pipeline (top 3 projects).')
            roadmap['180_days'].append('Secure financing and EPC partners for prioritized projects.')
            roadmap['365_days'].append('Commission first projects and secure offtake agreements.')
        elif 'bpo' in q or 'outsourcing' in q:
            kpis = ['Revenue per FTE', 'Automation rate (%)', 'NPS', 'Utilization']
            roadmap['90_days'].append('Identify automation pilots and quick-win processes.')
            roadmap['180_days'].append('Deploy pilots and measure efficiency improvements.')
            roadmap['365_days'].append('Scale automated services and launch new value-added offerings.')
        elif 'healthcare' in q or 'medical' in q:
            kpis = ['Adoption rate', 'Clinical validation completed', 'Regulatory milestones achieved', 'Patient satisfaction']
            roadmap['90_days'].append('Engage regulators and run compliance gap assessment.')
            roadmap['180_days'].append('Start pilot deployments with selected providers.')
            roadmap['365_days'].append('Expand commercial rollout and validate reimbursement models.')
        elif 'fintech' in q or 'payments' in q or 'financial' in q:
            kpis = ['TPV', 'Active merchants/users', 'Take rate (%)', 'Fraud rate']
            roadmap['90_days'].append('Complete regulatory and compliance assessment.')
            roadmap['180_days'].append('Launch sandbox pilots with merchant partners.')
            roadmap['365_days'].append('Scale product and grow TPV through partnerships.')
        else:
            kpis = ['Revenue growth', 'Market share', 'Customer satisfaction', 'Time to value']
            roadmap['90_days'].append('Conduct market validation and prioritize initiatives.')
            roadmap['180_days'].append('Run pilots and refine offerings.')
            roadmap['365_days'].append('Scale validated initiatives and measure KPIs.')

        return {
            'trends': trends,
            'positioning': positioning,
            'opportunities': opportunities,
            'risks': risks,
            'recommendations': recommendations,
            'kpis': kpis,
            'roadmap': roadmap,
        }

    def _parse_search_signals(self, search_summary: str) -> List[str]:
        lines = [line.strip() for line in search_summary.splitlines() if line.strip()]
        cleaned = []
        for line in lines:
            if line.startswith("Search Results for"):
                continue
            if line.startswith("No results found") or line.startswith("Error searching web"):
                continue
            cleaned.append(line)
        if cleaned:
            return cleaned
        if search_summary.strip():
            return [search_summary.strip()]
        return []

    def generate_structured_report_from_search(self, query: str, search_summary: str) -> str:
        """
        Generate a structured report from search results when the model output is not available.

        Args:
            query: User research question.
            search_summary: Search result text.

        Returns:
            A structured market research report.
        """
        topic = query.strip().rstrip('.')
        signals = self._parse_search_signals(search_summary)
        sector = self._infer_sector(query)
        focus = self._infer_focus(query)
        query_lower = query.lower()

        primary_signal = signals[0] if signals else ''
        if primary_signal and 'URL:' in primary_signal:
            primary_signal = primary_signal.split('URL:')[0].strip()

        report_context = (
            f"This structured report is generated from the query subject and current search signals. "
            f"It focuses on {focus} for the {sector}."
        )

        signal_insights = []
        for line in signals[:5]:
            if 'market trends' in line.lower() or 'growth' in line.lower() or 'forecast' in line.lower():
                signal_insights.append(f"Search signal suggests a strong focus on current growth outlook and market trends: {line}.")
            elif 'competitive' in line.lower() or 'market position' in line.lower() or 'strategy' in line.lower():
                signal_insights.append(f"Search signal highlights competitive positioning or strategy guidance: {line}.")
            elif 'customer' in line.lower() or 'demand' in line.lower():
                signal_insights.append(f"Search signal references customer demand or experience: {line}.")
            elif 'sustainability' in line.lower() or 'green' in line.lower() or 'energy' in line.lower():
                signal_insights.append(f"Search signal highlights sustainability or energy themes: {line}.")
            else:
                signal_insights.append(f"Search signal: {line}.")

        if not signal_insights:
            signal_insights = [f"Search signals were limited, so this report is based primarily on the query context for {sector}." ]

        sections = self._build_report_bullets(query, search_summary)

        report_lines = [
            'MARKET RESEARCH REPORT',
            '======================',
            f'Query: {topic}',
            '',
            'Executive Summary:',
            report_context,
            *(signal_insights[:2] if signal_insights else ['This report summarizes the current sector outlook.']),
            '',
            'Market Trends:',
        ]
        report_lines.extend([f'- {item}' for item in sections['trends']])
        report_lines.extend(['', 'Competitive Positioning:'] + [f'- {item}' for item in sections['positioning']])
        report_lines.extend(['', 'Strategic Opportunities:'] + [f'- {item}' for item in sections['opportunities']])
        report_lines.extend(['', 'Risks and Challenges:'] + [f'- {item}' for item in sections['risks']])
        report_lines.extend(['', 'Recommendations:'] + [f'- {item}' for item in sections['recommendations']])

        # KPIs
        report_lines.extend(['', 'Key Performance Indicators (KPIs):'])
        for k in sections.get('kpis', []):
            report_lines.append(f'- {k}')

        # Roadmap (90/180/365)
        report_lines.extend(['', '90/180/365 Roadmap:'])
        roadmap = sections.get('roadmap', {})
        if roadmap:
            report_lines.append('\n90 days:')
            for r in roadmap.get('90_days', []):
                report_lines.append(f'- {r}')
            report_lines.append('\n180 days:')
            for r in roadmap.get('180_days', []):
                report_lines.append(f'- {r}')
            report_lines.append('\n365 days:')
            for r in roadmap.get('365_days', []):
                report_lines.append(f'- {r}')

        # Sources / Search Signals
        report_lines.extend(['', 'Search Signals / Sources:'] + [f'- {item}' for item in signals[:10]])

        return '\n'.join(report_lines)


# Initialize the analyzer

data_analyzer = DataAnalyzer()
