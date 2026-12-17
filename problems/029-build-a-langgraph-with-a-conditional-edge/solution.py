def build_graph():
    """Return a compiled LangGraph that loops `work` then runs `finish`."""
    graph = StateGraph(State)
    def work(state):
        return {
            "log": ["work"],
            "count": state["count"] + 1,
        }
    def route_after_work(state):
        if state["count"] < 3:
            return "work"
        return "finish"
    def finish(state):
        return {"log": ["finish"]}
    graph.add_node("work", work)
    graph.add_node("finish", finish)

    graph.add_edge(START, "work")
    graph.add_conditional_edges("work", route_after_work)
    graph.add_edge("finish", END)

    return graph.compile()
