import os
import sys
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("TAVILY_API_KEY") or not os.getenv("GOOGLE_API_KEY"):
    print(" Error: API Keys are missing. Check .env file.")
    sys.exit(1)

from src.graph import app

def main():
    print(" MCP-Enhanced Wedding Planner Initialized!")
    print("---------------------------------------------")
    
    user_request = input("Describe the wedding plan > ")
    
    if not user_request:
        return
    
    initial_state = {
        "request": user_request,
        "context": {}, # Starts empty
        "flight_info": None,
        "venue_info": None,
        "playlist_info": None,
        "messages": []
    }
    
    print("\n Starting the MCP planning process...\n")
    
    final_state = app.invoke(initial_state)
            
    print("\n--------------------------------------------")
    print(" PLANNING COMPLETE! (Context-Aware Itinerary)")
    print("--------------------------------------------")
    
    ctx = final_state.get("context", {})
    print(f" CONTEXT DETECTED:")
    print(f"   - Theme:  {ctx.get('theme')}")
    print(f"   - Budget: {ctx.get('budget')}")
    print(f"   - Origin: {ctx.get('origin')}")
    print("-" * 20)
    
    print(f" FLIGHTS: {final_state.get('flight_info')}")
    print(f" VENUE:   {final_state.get('venue_info')}")
    print(f" MUSIC:   {final_state.get('playlist_info')}")

if __name__ == "__main__":
    main()  