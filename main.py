from fastapi import FastAPI, Query
from trendlens_ai.agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import asyncio

app = FastAPI()
session_service = InMemorySessionService()
runner = Runner(agent=root_agent, app_name="trendlens", session_service=session_service)

@app.get("/ask")
async def ask(q: str = Query(..., description="User query")):
    session_id = "demo"
    user_id = "nani"
    await session_service.create_session(app_name="trendlens", user_id=user_id, session_id=session_id)

    events = runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=types.Content(role="user", parts=[types.Part(text=q)]),
    )

    final_response = ""
    async for e in events:
        if e.is_final_response():
            final_response = e.content.parts[0].text
    return {"response": final_response}
