from typing import Optional, List
from typing_extensions import TypedDict
class AgentState(TypedDict):
    messages: List[str]
    intent: Optional[str]
    name: Optional[str]
    email: Optional[str]
    platform: Optional[str]