from gradio_ui import launch_app
from smolagents import FinalAnswerTool, LiteLLMModel, ToolCallingAgent
from tools.arxiv import ArxivSearchTool
from dotenv import load_dotenv
import os


load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")

final_answer = FinalAnswerTool()
arxiv_tool = ArxivSearchTool()

model = LiteLLMModel(
    model_id="anthropic/claude-3-5-haiku-20241022",
    api_key=api_key
)


agent = ToolCallingAgent(
    model=model,
    tools=[arxiv_tool, final_answer],
    max_steps=2,
)

if __name__ == "__main__":
    launch_app(agent)

































