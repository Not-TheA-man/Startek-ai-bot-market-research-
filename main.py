"""
Main Market Research AI Agent
"""
import json
import logging
import re
from datetime import datetime
from typing import Optional, List, Any

import requests
from langchain.llms.base import LLM

from config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    TEMPERATURE,
    COMPANY_NAME,
    LOG_LEVEL,
    SEARCH_RESULTS_LIMIT,
    MAX_TOKENS,
)
from tools import web_search_tool, report_generator

# Configure logging
logging.basicConfig(level=getattr(logging, LOG_LEVEL))
logger = logging.getLogger(__name__)


class GroqLLM(LLM):
    """Direct LangChain wrapper for Groq inference via HTTP."""

    model_name: str
    api_key: str
    temperature: float = 0.2
    max_output_tokens: int = 2000

    def __init__(self, **kwargs: Any):
        super().__init__(**kwargs)

        if not self.api_key:
            raise ValueError("Missing GROQ_API_KEY for Groq LLM")

    @property
    def _identifying_params(self) -> dict[str, Any]:
        return {
            "model_name": self.model_name,
            "temperature": self.temperature,
            "max_output_tokens": self.max_output_tokens,
        }

    @property
    def _llm_type(self) -> str:
        return "groq"

    def _call(
        self,
        prompt: str,
        stop: Optional[List[str]] = None,
        run_manager: Optional[Any] = None,
        **kwargs: Any,
    ) -> str:
        endpoint = "https://api.groq.com/openai/v1/chat/completions"
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": kwargs.get("temperature", self.temperature),
            "max_completion_tokens": kwargs.get("max_output_tokens", self.max_output_tokens),
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        response = requests.post(endpoint, headers=headers, json=payload, timeout=90)
        response.raise_for_status()
        data = response.json()

        choices = data.get("choices") or []
        if not choices:
            return json.dumps(data, ensure_ascii=False)

        content = choices[0].get("message", {}).get("content", "")
        return str(content).strip()


class MarketResearchAgent:
    """AI Agent for market research and competitive analysis"""

    def __init__(self):
        self.llm = self._create_llm()
        if self.llm:
            logger.info(f"Market Research Agent initialized for {COMPANY_NAME}")
        else:
            logger.warning("No AI model configured. Set GROQ_API_KEY to enable Groq output.")

    def _create_llm(self) -> Optional[object]:
        """Return a configured Groq LLM instance."""
        if GROQ_API_KEY:
            try:
                llm = GroqLLM(
                    model_name=GROQ_MODEL,
                    api_key=GROQ_API_KEY,
                    temperature=TEMPERATURE,
                    max_output_tokens=MAX_TOKENS,
                )
                logger.info("Using Groq model %s", GROQ_MODEL)
                return llm
            except Exception as e:
                logger.error("Groq LLM initialization failed: %s", e)

        logger.warning("No Groq provider configured. Set GROQ_API_KEY in the environment.")
        return None

    def _sanitize_search_query(self, query: str) -> str:
        text = query.strip()
        text = re.sub(r"^(please\s+|kindly\s+)", "", text, flags=re.I)
        match = re.search(
            r"(?:report|analysis|research|study|overview)\s+(?:on|about|for|in)\s+(.*)$",
            text,
            flags=re.I,
        )
        if match:
            text = match.group(1)
        else:
            text = re.sub(
                r"^(provide|give|show|write|create|generate|produce|offer|compose|prepare)\b.*?\b(?:market\s+research\s+report|market\s+research|market\s+analysis|analysis|report|research)\b(?:\s+on|\s+about|\s+for|\s+in)?\s*",
                "",
                text,
                flags=re.I,
            )
            text = re.sub(r"^(provide|give|show|write|create|generate|produce|offer|compose|prepare)\b\s*", "", text, flags=re.I)
        text = re.sub(r"\s+", " ", text).strip().strip('.?')
        if not text:
            return query
        return text

    def _prepare_search_query(self, query: str) -> str:
        core = self._sanitize_search_query(query)
        core = re.sub(r"\bhow\s+(many|much)\b", "sales", core, flags=re.I)
        core = re.sub(r"\bvehicles?\b", "cars", core, flags=re.I)
        core = re.sub(r"\bauto(motive)?\b", "car", core, flags=re.I)
        tokens = re.findall(r"\w+", core.lower())
        stopwords = {
            'a', 'an', 'the', 'and', 'or', 'for', 'to', 'of', 'in', 'on', 'with',
            'by', 'from', 'at', 'as', 'its', 'is', 'are', 'this', 'that', 'which',
            'per', 'via', 'provide', 'report', 'analysis', 'market', 'research'
        }
        keywords = [token for token in tokens if token not in stopwords]
        if not keywords:
            return core
        if len(keywords) > 12:
            keywords = keywords[:12]
        return " ".join(keywords)

    def _build_alternative_search_query(self, query: str) -> str:
        core = self._sanitize_search_query(query)
        query_terms = core.lower()
        brand_names = [
            'volvo', 'bmw', 'tesla', 'toyota', 'ford', 'mercedes', 'audi', 'honda',
            'nissan', 'hyundai', 'kia', 'volkswagen', 'chevrolet', 'porsche'
        ]
        brand = next((name for name in brand_names if name in query_terms), None)
        year_match = re.search(r"\b(20\d{2})\b", query_terms)
        year = year_match.group(1) if year_match else None

        if brand and ('sold' in query_terms or 'sales' in query_terms or 'units' in query_terms):
            query_phrase = f"{brand} cars sold"
            if year:
                query_phrase += f" {year}"
            query_phrase += " global"
            return self._prepare_search_query(query_phrase)

        if 'car' in query_terms or 'cars' in query_terms or 'vehicle' in query_terms or 'auto' in query_terms:
            if year:
                return self._prepare_search_query(f"{core} {year} global sales")
            return self._prepare_search_query(f"{core} global sales")

        if year:
            core = f"{core} {year}"
        if 'trend' not in query_terms:
            core = f"{core} market trends"
        if 'competitive' not in query_terms and 'strategy' not in query_terms:
            core = f"{core} competitive strategy"
        return self._prepare_search_query(core)

    def _is_generic_response(self, summary: str) -> bool:
        if not summary or len(summary.strip()) < 180:
            return True
        lower = summary.lower()
        generic_markers = [
            "this query is best answered",
            "if you provide",
            "specific industry",
            "more detail",
            "additional detail",
            "please provide",
            "need more information",
            "not enough information",
            "if you can provide",
        ]
        if any(marker in lower for marker in generic_markers):
            return True
        if "executive summary" not in lower or "market trends" not in lower:
            return True
        return False

    def _build_research_prompt(self, query: str, search_summary: str) -> str:
        now = datetime.now().strftime("%B %d, %Y")
        return (
            "You are an expert market research analyst. Use the live search data below and the current date "
            f"({now}) to answer the user query. Do not invent facts, and do not ask the user for more detail. "
            "Focus on specific industry terms, market dynamics, competitive forces, trends, growth drivers, risks, and data-driven recommendations. "
            "Write a detailed, PDF-ready long-form report with professional headings and actionable guidance. "
            "Target 3,500 to 5,000 words when the evidence supports that depth. "
            "Treat search snippets as evidence leads, not unquestionable facts. Do not state a numeric claim unless the live search data supports it. "
            "Cite the relevant source URL inline for important factual and numeric claims. Clearly label estimates, evidence gaps, and confidence levels.\n\n"
            f"USER QUERY: {query}\n\n"
            "LIVE SEARCH RESULTS:\n"
            f"{search_summary}\n\n"
            "REQUIREMENTS:\n"
            "- Include sections: Executive Summary, Research Scope and Methodology, Market Definition, Market Size and Forecast, Customer Segmentation, Market Trends, Competitive Benchmarking, Pricing Analysis, Technology Trends, Regulatory Environment, Distribution Channels, SWOT Analysis, Strategic Opportunities, Market Entry Strategy, 12-Month Roadmap, KPIs, Risks and Mitigations, Recommendations, Sources, and Confidence Assessment.\n"
            "- Use specific industry terminology and explain why findings matter for the business.\n"
            "- Support factual and numeric claims with inline source URLs when available.\n"
            "- Separate sourced facts from analyst interpretation.\n"
            "- Use tables or concise bullets where they improve readability.\n"
            "- Do not use hedge phrases like 'if you provide' or 'need more information'.\n"
            "- If evidence is limited, do not manufacture numbers. Explain the gap and provide a validation plan.\n"
            "- End the report with a fenced ```chart-data block containing valid JSON with a charts array. Include up to three sourced bar-chart datasets using this shape: {\"charts\":[{\"title\":\"...\",\"unit\":\"...\",\"source\":\"https://...\",\"labels\":[\"...\"],\"values\":[1,2]}]}. Each chart must have 2-8 labels, matching numeric values, and a source URL from the live search evidence. Use {\"charts\":[]} if evidence does not support a chart.\n"
            "- Answer directly in a business-friendly professional format.\n"
        )

    def _trim_search_summary(self, search_summary: str, max_chars: int = 18000) -> str:
        if len(search_summary) <= max_chars:
            return search_summary
        return search_summary[:max_chars].rsplit("\n", 1)[0] + "\n...[truncated]"

    def _build_research_search_queries(self, query: str) -> List[str]:
        """Create focused searches so broad reports are not based on one overloaded query."""
        core = self._extract_research_subject(query)
        chart_terms = "statistics data chart"
        if re.search(r"\b(electric\s+bikes?|e[-\s]?bikes?|electric\s+scooters?|two[-\s]?wheelers?)\b", core, flags=re.I):
            core = re.sub(r"\belectric\s+bikes?\b", "electric two wheeler", core, flags=re.I)
            core = re.sub(r"\be[-\s]?bikes?\b", "electric two wheeler", core, flags=re.I)

        return [
            self._prepare_search_query(query),
            f"{core} market size growth forecast {chart_terms}",
            f"{core} customer segments pricing distribution channels",
            f"{core} leading brands competitors market share sales",
            f"{core} technology trends regulations incentives risks",
        ]

    def _extract_research_subject(self, query: str) -> str:
        core = self._sanitize_search_query(query)
        core = re.sub(
            r"^(create|generate|produce|prepare|write|analyze|evaluate|summarize)\b\s*",
            "",
            core,
            flags=re.I,
        )
        core = re.sub(
            r"^(a|an)?\s*(comprehensive|detailed|full)?\s*(market\s+research\s+)?(report|analysis)\s+(on|about|for)\s+",
            "",
            core,
            flags=re.I,
        )
        core = re.split(
            r"\b(?:include|including|identify|evaluate|recommend|summarize|with sourced|with statistics)\b",
            core,
            maxsplit=1,
            flags=re.I,
        )[0]
        core = core.strip(" .,:;")
        if len(core.split()) > 14:
            core = " ".join(core.split()[:14])
        if not core:
            core = self._sanitize_search_query(query).strip(" .,:;")
        return core

    def _gather_research_evidence(self, query: str) -> str:
        sections = []
        seen_queries = set()
        for search_query in self._build_research_search_queries(query):
            normalized = search_query.lower().strip()
            if not normalized or normalized in seen_queries:
                continue
            seen_queries.add(normalized)
            logger.info("Focused search query: %s", search_query)
            results = web_search_tool.search(search_query, max_results=min(5, SEARCH_RESULTS_LIMIT))
            if "No results found" in results or results.startswith("Error searching web"):
                continue
            sections.append(f"### Search topic: {search_query}\n{results.strip()}")
        return "\n\n".join(sections)

    def _is_search_results_low_quality(self, search_results: str) -> bool:
        if not search_results or 'no results found' in search_results.lower():
            return True
        low_quality_markers = [
            'wikipedia', 'definition', 'meaning of', 'dictionary', 'thesaurus',
            'youtube', 'images', 'translate', 'news', 'shopping',
        ]
        found = sum(1 for marker in low_quality_markers if marker in search_results.lower())
        if found >= 4:
            return True
        if found >= 3 and search_results.lower().count('url:') <= 5:
            return True
        if search_results.lower().count('url:') < 2:
            return True
        return False

    def _save_report(self, query: str, report_text: str) -> str:
        title = query.strip().replace('\n', ' ')[:120]
        saved = report_generator.generate_market_research_report(
            title=title,
            research_findings=report_text,
            recommendations="See the report contents above for the full set of strategic recommendations.",
            company_name=COMPANY_NAME,
        )
        return saved

    def research(self, query: str) -> str:
        """Run the research flow using live search first, then summarize with the LLM."""
        logger.info("Starting research for query: %s", query)

        search_query = self._prepare_search_query(query)
        logger.info("Search query: %s", search_query)
        search_results = self._gather_research_evidence(query)
        if self._is_search_results_low_quality(search_results):
            logger.warning("Initial search results appear low quality; trying alternative query")
            alternative_query = self._build_alternative_search_query(query)
            logger.info("Alternative search query: %s", alternative_query)
            alt_results = web_search_tool.search(alternative_query, max_results=SEARCH_RESULTS_LIMIT)
            if not self._is_search_results_low_quality(alt_results):
                search_query = alternative_query
                search_results = alt_results
            else:
                logger.warning("Alternative search query also returned low-quality results")
        is_search_unavailable = (
            "No results found" in search_results or
            search_results.startswith("Error searching web") or
            "Search results were unavailable" in search_results
        )

        if is_search_unavailable:
            logger.warning("Web search returned no results or error")
            return (
                "ERROR: Live web search returned no usable results. "
                "AI output cannot be generated without search data."
            )

        if self.llm is None:
            logger.error("Groq model unavailable. No AI output can be generated.")
            return (
                "ERROR: Groq model unavailable. "
                "Configure GROQ_API_KEY and ensure it is valid to generate AI output."
            )

        prompt = self._build_research_prompt(query, self._trim_search_summary(search_results))
        try:
            summary = self.llm.invoke(
                prompt,
                max_output_tokens=MAX_TOKENS,
                temperature=0.2,
            )
            if summary and not self._is_generic_response(summary):
                saved = self._save_report(query, summary.strip())
                return (
                    "LIVE MARKET RESEARCH SUMMARY\n"
                    "===========================\n\n"
                    f"{summary.strip()}\n\n"
                    f"{saved}\n"
                    "SOURCE: Live search results combined with Groq analysis."
                )
            logger.error("Detected low-quality or generic LLM response. No fallback mode is enabled.")
            return (
                "ERROR: LLM output was not sufficient. "
                "No fallback report generation is enabled. Please retry with a different query or check model configuration."
            )
        except Exception as e:
            logger.error("LLM summarization failed: %s", e)
            return (
                "ERROR: Groq summarization failed. "
                "No fallback mode is enabled. Please check GROQ_API_KEY, model configuration, and retry later."
            )

    def reset_memory(self):
        logger.info("Memory cleared")


def main():
    print(f"\nWelcome to {COMPANY_NAME} Market Research AI Agent")
    print("=" * 60)
    agent = MarketResearchAgent()

    print("Type 'exit' to quit, 'clear' to reset memory.")
    while True:
        try:
            q = input("Your Research Query: ").strip()
        except EOFError:
            break

        if not q:
            continue
        if q.lower() == "exit":
            break
        if q.lower() == "clear":
            agent.reset_memory()
            print("Memory cleared.")
            continue

        print("Searching...\n")
        res = agent.research(q)
        print(f"\nResult:\n{res}\n")


if __name__ == "__main__":
    main()
