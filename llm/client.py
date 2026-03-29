import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# Configuration
# --------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in .env file")

DEFAULT_MODEL = "openai/gpt-oss-120b"
DEFAULT_TEMPERATURE = 0.2

# --------------------------------------------------
# Initialize LLM (once)
# --------------------------------------------------
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model=DEFAULT_MODEL,
    temperature=DEFAULT_TEMPERATURE,
)

# --------------------------------------------------
# LLM call wrapper
# --------------------------------------------------
def generate_response(
    prompt: str,
    system_prompt: str | None = None,
) -> str:
    """
    Generate a response using Groq via LangChain.

    Args:
        prompt (str): User prompt
        system_prompt (str): Optional system instruction

    Returns:
        str: Generated response text
    """

    messages = []

    if system_prompt:
        messages.append(SystemMessage(content=system_prompt))

    messages.append(HumanMessage(content=prompt))

    response = llm.invoke(messages)

    return response.content.strip()
