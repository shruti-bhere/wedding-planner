import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from src.state import WeddingState
from src.tools import mcp_server

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

def get_clean_text(response):
    content = response.content
    if isinstance(content, list):
        return "".join([block.get("text", "") for block in content if "text" in block]).strip()
    return str(content).strip()

def context_builder_node(state: WeddingState):
    """
    First Agent: Analyzes the raw request to build a rich Context Object.
    Extracts Budget, Theme, Guest Count, Location into a dictionary.
    """
    print(" Context Agent is analyzing request...")
    
    prompt = f"""
    Analyze this wedding request: "{state['request']}"
    Return a JSON object with these keys (guess if not specified):
    - location (e.g. New York)
    - origin (e.g. Chicago)
    - guest_count (e.g. 100)
    - budget (e.g. Moderate, Luxury, Cheap)
    - theme (e.g. Romantic, Modern, Rustic)
    Only return the JSON string.
    """
    response = llm.invoke(prompt)
    text = get_clean_text(response)
    
    try:
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]
        context_data = json.loads(text)
    except:
        print("    (Using default context due to parsing error)")
        context_data = {"location": "New York", "origin": "London", "guest_count": "100", "budget": "Standard", "theme": "Classic"}
        
    return {"context": context_data}

def flights_agent(state: WeddingState):
    ctx = state["context"]
    print(f" flights Agent checking: {ctx['origin']} -> {ctx['location']}")
    
    result = mcp_server.call_tool("search_flights", origin=ctx['origin'], destination=ctx['location'])
    return {"flight_info": result}

def venue_agent(state: WeddingState):
    ctx = state["context"]
    print(f" Venue Agent scouting: {ctx['location']} ({ctx['guest_count']} guests, {ctx['budget']} budget)")
    
    result = mcp_server.call_tool("find_venues", location=ctx['location'], guest_count=str(ctx['guest_count']), budget=ctx['budget'])
    return {"venue_info": result}

def playlist_agent(state: WeddingState):
    ctx = state["context"]
    print(f" Playlist Agent composing for vibe: {ctx['theme']}")
    
    result = mcp_server.call_tool("generate_playlist", vibe=ctx['theme'])
    return {"playlist_info": result}

def coordinator_node(state: WeddingState):
    if not state.get("context"):
        return {"next_agent": "context_builder"}
    
    if not state.get("flight_info"):
        return {"next_agent": "flights"}
    if not state.get("venue_info"):
        return {"next_agent": "venue"}
    if not state.get("playlist_info"):
        return {"next_agent": "playlist"}
    
    return {"next_agent": "FINISH"}

workflow = StateGraph(WeddingState)

workflow.add_node("coordinator", coordinator_node)
workflow.add_node("context_builder", context_builder_node)
workflow.add_node("flights", flights_agent)
workflow.add_node("venue", venue_agent)
workflow.add_node("playlist", playlist_agent)

workflow.set_entry_point("coordinator")

def router(state):
    return state["next_agent"]

workflow.add_conditional_edges(
    "coordinator",
    router,
    {
        "context_builder": "context_builder",
        "flights": "flights",
        "venue": "venue",
        "playlist": "playlist",
        "FINISH": END
    }
)
workflow.add_edge("context_builder", "coordinator")
workflow.add_edge("flights", "coordinator")
workflow.add_edge("venue", "coordinator")
workflow.add_edge("playlist", "coordinator")

app = workflow.compile()