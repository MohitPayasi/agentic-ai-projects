import streamlit as st
from src.langgraphagenticai.ui.streamlitui.display_result import DisplayResultStreamlit
from src.langgraphagenticai.ui.streamlitui.loadui import loadstreamlitui
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.llm.groqllm import GroqLLM


def load_langgraph_agentiai_app():
    """
    Loads and initializes the LangGraph Agentic AI app in the Streamlit UI.
    """
    # LOAD UI
    UI = loadstreamlitui()
    user_input = UI.load_streamlit_ui()

    if not user_input:
        st.error('Failed to load user input from the UI')
        return None

    user_msg = st.chat_input('enter your messages')
    if user_msg:
        try:
            obj_llm = GroqLLM(user_control_input=user_input)
            model = obj_llm.get_llm_model()
            if not model:
                st.error('LLM model could not be initialized')
                return

            usecase = user_input.get('Selected_Usecase')
            if not usecase:
                st.error('No usecase is selected')
                return

            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(usecase, graph, user_msg).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Exception occurred while setting up the graph - {e}")
                return
        except Exception as e:
            st.error(f"Error: Exception occurred - {e}")
            return
