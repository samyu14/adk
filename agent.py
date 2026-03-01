import asyncio
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.adk.tools.preload_memory_tool import PreloadMemoryTool
from google.genai.types import Content,Part
from dotenv import load_dotenv

load_dotenv()

# using a state variable now
agent = LlmAgent(
    model='gemini-2.5-flash',
    name='FlightAgent',
    description="Your departure city is {departure} "
    "Tell me the optimal route between flights",
    tools=[PreloadMemoryTool()]
)

runner = InMemoryRunner(agent=agent, app_name="agents")

async def run_dialogue():
    session_id = "session_1"

    await runner.session_service.create_session(
        app_name=runner.app_name,
        user_id="user_1",
        session_id=session_id
    )

    print("User: I am travelling to Bangalore.")
    content =Content(role="user", parts=[Part(text="I am travelling to Bangalore.")])

    async for event in runner.run_async(user_id="user_1", session_id=session_id, new_message=content):
        if event.content and event.content.parts and event.author != "user":
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")
    
    session = await runner.session_service.get_session(app_name=runner.app_name,user_id="user_1", session_id=session_id)
    await runner.memory_service.add_session_to_memory(session)


    print("\n")
    print("Where am i travelling to?")

    content = Content(role="user", parts=[Part(text="Where am i travelling to?")])

    async for event in runner.run_async(user_id="user_1", session_id=session_id, new_message=content):
        if event.content and event.content.parts and event.author != "user":
            for part in event.content.parts:
                if part.text:
                    print(f"Agent: {part.text}")

asyncio.run(run_dialogue())

       

