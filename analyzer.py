"""LangChain analysis chain (Groq, or Ollama if no key), shared by the CLI and the web app."""
import os
from functools import lru_cache
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()


class FeedbackAnalysis(BaseModel):
    sentiment: Literal["Positive", "Negative", "Neutral", "Mixed"]
    score: int = Field(ge=0, le=100, description="Satisfaction from 0 (furious) to 100 (delighted)")
    emotion: str = Field(description="Main emotion in one word")
    urgency: Literal["Low", "Medium", "High"]
    category: str = Field(description="Main feedback category")
    summary: str = Field(description="Short feedback summary")
    key_issues: list[str] = Field(description="Customer issues")
    action_items: list[str] = Field(description="Recommended actions")
    suggested_reply: str = Field(description="Polite 2-3 sentence reply to the customer")


def get_llm():
    if os.getenv("GROQ_API_KEY"):
        from langchain_groq import ChatGroq
        return ChatGroq(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            temperature=0,
            model_kwargs={"response_format": {"type": "json_object"}},
        )
    from langchain_ollama import ChatOllama
    return ChatOllama(model="qwen2.5:latest", temperature=0, format="json")


@lru_cache(maxsize=1)
def get_chain():
    parser = PydanticOutputParser(pydantic_object=FeedbackAnalysis)
    prompt = PromptTemplate(
        template=(
            "Analyze the customer feedback.\n\nFeedback:\n{feedback}\n\n"
            "Use only information supported by the feedback. Do not invent details. "
            "Do not promise refunds or dates in the reply.\n\n{format_instructions}"
        ),
        input_variables=["feedback"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    return prompt | get_llm() | parser


def analyze(feedback: str) -> FeedbackAnalysis:
    return get_chain().invoke({"feedback": feedback})
