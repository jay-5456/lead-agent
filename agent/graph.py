from langgraph.graph import StateGraph, END
from agent.state import AgentState
from agent.intent import detect_intent
from agent.tools import mock_lead_capture
from rag.retriever import get_retriever
retriever = get_retriever()
def handle_unknown(state: AgentState):
    state["messages"].append(
        "I can help with pricing, features, or getting you started with AutoStream 😊"
    )
    return state
def classify_intent(state: AgentState):
    if state.get("intent") == "HIGH_INTENT":
        return state
    user_message = state["messages"][-1]
    state["intent"] = detect_intent(user_message)
    return state
def handle_greeting(state: AgentState):
    state["messages"].append(
        "Hi! 👋 I can help you with AutoStream pricing, features, or getting started."
    )
    return state
def handle_info_query(state: AgentState):
    query = state["messages"][-1]
    docs = retriever.invoke(query)
    context = "\n".join([doc.page_content for doc in docs])
    response = (
        "Here’s what I found based on our official information:\n\n"
        f"{context}"
    )
    state["messages"].append(response)
    return state
def route_intent(state: AgentState):
    if state["intent"] == "GREETING":
        return "greeting"
    if state["intent"] == "HIGH_INTENT":
        return "high_intent"
    if state["intent"] == "INFO_QUERY":
        return "info"
    return "unknown"
def handle_high_intent(state: AgentState):
    if not state.get("name"):
        state["messages"].append("Great! 😊 May I know your name?")
        return state
    if not state.get("email"):
        state["messages"].append("Thanks! Could you share your email address?")
        return state
    if not state.get("platform"):
        state["messages"].append(
            "Which creator platform do you use? (YouTube, Instagram, etc.)"
        )
        return state
    from agent.tools import mock_lead_capture
    mock_lead_capture(state["name"], state["email"], state["platform"])
    state["messages"].append(
        "You're all set! 🎉 Our team will reach out shortly."
    )
    return state
def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("classify", classify_intent)
    graph.add_node("greeting", handle_greeting)
    graph.add_node("info", handle_info_query)
    graph.add_node("high_intent", handle_high_intent)
    graph.add_node("unknown", handle_unknown)
    graph.set_entry_point("classify")
    graph.add_conditional_edges(
    "classify",
    route_intent,
    {
        "greeting": "greeting",
        "info": "info",
        "high_intent": "high_intent",
        "unknown": "unknown",
    },
)
    graph.add_edge("greeting", END)
    graph.add_edge("info", END)
    graph.add_edge("high_intent", END)
    graph.add_edge("unknown", END)
    return graph.compile()