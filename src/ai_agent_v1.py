import uuid
import logging
from dotenv import load_dotenv
from os import environ

from langchain_openai import AzureChatOpenAI
from langchain_community.tools import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import MemorySaver
from src.tools.get_orders_v1 import get_orders_v1
from src.tools.get_projects_v1 import get_projects_v1
from src.tools.global_search_v1 import global_search_v1

load_dotenv()
GROQ_API_KEY = environ.get("GROQ_API_KEY")
OPENAI_API_KEY = environ.get("OPENAI_API_KEY")
TAVILY_API_KEY = environ.get("TAVILY_API_KEY")
AZURE_OPENAI_API_DEPLOYMENT_NAME = environ.get("AZURE_OPENAI_API_DEPLOYMENT_NAME")
AZURE_OPENAI_API_KEY = environ.get("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_API_VERSION = environ.get("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_ENDPOINT = environ.get("AZURE_OPENAI_ENDPOINT")

logger = logging.getLogger(__name__)

memory = MemorySaver()

# The thread is a unique key that identifies this particular conversation
thread_id = uuid.uuid4()

def get_response_from_ai_agent_v1(model_name, query, allow_search, prompt, thread_id):
    logger.info(f"Invoking AI agent v1 with model: {model_name}, allow_search: {allow_search}, prompt: {prompt}")
    azure_openai_llm = AzureChatOpenAI(
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_deployment=AZURE_OPENAI_API_DEPLOYMENT_NAME,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        model_name=model_name,
    )

    tools = [global_search_v1, get_orders_v1, get_projects_v1]
    if allow_search:
        search_tool = TavilySearchResults(tavily_api_key=TAVILY_API_KEY, max_results=2)
        tools.append(search_tool)

    # Enhanced system prompt to encourage single tool use and rich formatting
    enhanced_prompt = f"""
{prompt}

TOOL USAGE POLICY:
- You MUST always call the global_search_v1 tool first for any search query.
- Only if global_search_v1 returns no results, you may then call get_orders_v1 or get_projects_v1 as appropriate.
- Do NOT call get_orders_v1 or get_projects_v1 unless global_search_v1 has already been called and returned no results.

CRITICAL INSTRUCTIONS - FOLLOW EXACTLY:
1. When you need data, make ONE tool call only
2. As soon as you get the tool result, IMMEDIATELY format it using the formatting rules below and respond
3. DO NOT analyze, interpret, or make additional tool calls
4. DO NOT ask follow-up questions or request more information
5. The tool result IS your final answer - just format it nicely

FORMATTING RULES:
- Use **bold** for important information like file numbers, names, statuses
- Use ### for main headers and sections
- Use bullet points (- ) for lists and organized information
- Use `code blocks` for IDs, technical details, and exact values
- Use > blockquotes for important notes or highlights
- Add appropriate spacing and structure for readability
- For dates it should be in the format: "MM/DD/YYYY" (e.g., "01/31/2023")
- For any status or enum value (like 'order_processing', 'in_escrow', etc.), convert it to a human-readable format by replacing underscores with spaces and capitalizing each word (e.g., 'order_processing' → 'Order Processing').

STOP CONDITION: After formatting the tool result, you MUST stop and return the response. Do not continue processing.
"""

    agent_kwargs = {
        "model": azure_openai_llm,
        "tools": tools,
        "prompt": enhanced_prompt,
        # Single tool call approach - no interrupts
    }
    config = {"recursion_limit": 10}  # Increased recursion limit to allow more steps
    if thread_id is not None:
        agent_kwargs["checkpointer"] = memory
        config.update({"configurable": {"thread_id": thread_id}})
    
    agent = create_react_agent(**agent_kwargs)
    input_message = HumanMessage(content=query)
    logger.info(f"Agent v1 input message: {query}")
    
    try:
        response = agent.invoke({"messages": [input_message]}, config)
        final_response = response["messages"][-1].content
        logger.info(f"Agent v1 response: {final_response}")
        return final_response
    except Exception as e:
        logger.error(f"Error in agent v1 execution: {e}")
        return f"Sorry, I encountered an error while processing your request: {str(e)}"
