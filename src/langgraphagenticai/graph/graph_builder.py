from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages

class GraphBuilder:
    def __init__(self, model):
        self.llm=model
        self.graph
