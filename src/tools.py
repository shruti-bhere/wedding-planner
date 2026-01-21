from tavily import TavilyClient
import os

class MCPServer:
    def __init__(self):
        self.registry = {}
        self.tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    def register_tool(self, name, func):
        """Registers a tool in the MCP protocol style."""
        self.registry[name] = func

    def call_tool(self, name, **kwargs):
        """Executes a tool via the standardized MCP interface."""
        if name not in self.registry:
            raise ValueError(f"Tool '{name}' not found in MCP Registry.")
        
        print(f"  [MCP Protocol] Executing tool: {name}")
        return self.registry[name](**kwargs)

def _tavily_search(query):
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    try:
        return tavily.search(query)["results"][0]["content"]
    except:
        return "No specific details found on the web."

def search_flights(origin: str, destination: str) -> str:
    """Finds flight options."""
    return _tavily_search(f"flights from {origin} to {destination}")

def find_venues(location: str, guest_count: str, budget: str) -> str:
    """Finds venues considering budget and count."""
    return _tavily_search(f"wedding venues in {location} for {guest_count} people budget {budget}")

def generate_playlist(vibe: str) -> str:
    """Creates a playlist."""
    return f"Playlist: 1. '{vibe} Anthem', 2. 'Sweet {vibe} Melodies', 3. 'Classic {vibe} Hits'"

mcp_server = MCPServer()
mcp_server.register_tool("search_flights", search_flights)
mcp_server.register_tool("find_venues", find_venues)
mcp_server.register_tool("generate_playlist", generate_playlist)