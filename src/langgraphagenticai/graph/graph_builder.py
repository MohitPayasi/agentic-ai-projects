from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.basic_chatbot_node import basic_chatbot_node


class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):
        """Building a basic chatbot using LangChain and LangGraph."""
        self.basic_chatbot_node = basic_chatbot_node(self.llm)
        self.graph_builder.add_node('chatbot', self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, 'chatbot')
        self.graph_builder.add_edge('chatbot', END)

    def setup_graph(self, usecase: str):
        """Sets up and compiles the graph for the selected use case."""
        if usecase == 'Basic Chatbot':
            self.basic_chatbot_build_graph()
        else:
            raise ValueError(f"Unsupported usecase: {usecase}")

        return self.graph_builder.compile()
