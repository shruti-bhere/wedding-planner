from typing import TypedDict, Annotated, List, Optional, Dict, Any
import operator

class WeddingState(TypedDict):
    request: str
    context: Dict[str, Any] 
    
    flight_info: Optional[str]
    venue_info: Optional[str]
    playlist_info: Optional[str]
    
    messages: Annotated[List[str], operator.add]
    next_agent: str