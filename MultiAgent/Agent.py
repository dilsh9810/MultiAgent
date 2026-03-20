from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools

from dotenv import load_dotenv

load_dotenv()

web_search_agent = Agent(

    name = "Web Agent",
    description = "Agent who is the searching content from the web",
    model = Groq(id="llama-3.3-70b-versatile"),
    tools = [DuckDuckGo()],
    instructions = "Always include the sources",
    show_tool_calls = True,
    markdown = True,
    debug_mode=True

)

finance_agent = Agent(

    name = "Finance Agent",
    description = "Your task is to find the financial information",
    model = Groq(id="llama-3.3-70b-versatile"),
    tools = [YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True, company_news=True)],
    instructions =["Use tables for display the data"],
    show_tool_calls = True,
    markdown = True,
    debug_mode=True

)

team_agent = Agent(

    team = [web_search_agent, finance_agent],
    model = Groq(id="llama-3.3-70b-versatile"),
    instructions = ["Always include the sources", "Use tables to display data"],
    show_tool_calls = True,
    markdown = True,
    debug_mode=True

)

team_agent.print_response("Summarize analyst recommendation", stream= True)

