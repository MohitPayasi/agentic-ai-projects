from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.tools.search_tool import get_tools, create_tool_node
from src.langgraphagenticai.nodes.basic_chatbot_node import basic_chatbot_node
from src.langgraphagenticai.nodes.chatbot_with_tool_node import chatbot_with_tool_node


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
        """Build chatbot with tool integration."""
        tools = get_tools()
        tool_node = create_tool_node(tools)

        llm = self.llm
        obj_chatbot_with_node = chatbot_with_tool_node(llm)
        chatbot_node = obj_chatbot_with_node.create_chat_bot(tools)

        self.graph_builder.add_node('chatbot', chatbot_node)
        self.graph_builder.add_node('tools', tool_node)

        self.graph_builder.add_edge(START, 'chatbot')
        self.graph_builder.add_conditional_edges('chatbot', tools_condition)
        self.graph_builder.add_edge('tools', 'chatbot')

    def ai_news_builder_graph(self):
        # add nodes
        self.graph_builder.add_node('fetch_news',"")
        self.graph_builder.add_node('summarise_news',"")
        self.graph_builder.add_node('save_result','')
         # add edge
        self.graph_builder.set_entry_point('fetch_news')
        self.graph_builder.add_edge('fetch_news','summarise_news')
        self.graph_builder.add_edge('summarise_news','save_result')
        self.graph_builder.add_edge('save_result',END)

    def setup_graph(self, usecase: str):
        """Sets up and compiles the graph for the selected use case."""
        if usecase == 'Basic Chatbot':
            self.basic_chatbot_build_graph()
        elif usecase == 'CHATBOT WITH WEB':
            self.chatbot_with_tools_build_graph()
        else:
            raise ValueError(f"Unsupported usecase: {usecase}")

        return self.graph_builder.compile()
