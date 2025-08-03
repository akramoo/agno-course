from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.yfinance import YFinanceTools
from const.values import API_KEY

# from tools.get_hackernews_stories import get_top_hackernews_stories

agent = Agent(
    model=Gemini(id="gemini-2.0-flash", api_key=API_KEY),
    tools=[
        YFinanceTools(
            stock_price=True,
            company_info=True,
        ),
        # get_top_hackernews_stories
    ],
    instructions="Use tables to display data. Don't include any other text.",
    markdown=True,
)

agent.print_response(
    "What is the stock price of Apple and it's information?", stream=True
)
# agent.print_response("Summarize the top 5 stories on hackernews?", stream=True)
