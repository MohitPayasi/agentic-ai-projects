from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.tools.search_tool import get_tools,create_tool_node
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

        
    
    def chatbot_with_tools_build_graph(self):
        """Build chatbot woth tool integration"""
        tools= get_tools()
        tool_node = create_tool_node(tools)

        llm= self.llm
        self.basic_chatbot_node = basic_chatbot_node(self.llm)

        # define chatbot node

        self.graph_builder.add_node(name='chatbot',self.basic_chatbot_node.process)
        self.graph_builder.add_node('tools',tool_node)

        self.graph_builder.add_edge(START,'chatbot')
        self.graph_builder.add_conditional_edges('chatbot',tools_condition)
        self.graph_builder.add_edge('tools','chatbot')
        self.graph_builder.add_edge('chatbot',END)

    def setup_graph(self, usecase: str):
        """Sets up and compiles the graph for the selected use case."""
        if usecase == 'Basic Chatbot':
            self.basic_chatbot_build_graph()
        if usecase == 'CHATBOT WITH WEB':
            self.chatbot_with_tools_build_graph()
        else:
            raise ValueError(f"Unsupported usecase: {usecase}")

        return self.graph_builder.compile()
