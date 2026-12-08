import streamlit as st

from src.langgraphagenticai.ui.streamlitui.loadui import loadstreamlitui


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
            # TODO: Import and initialize GroqLLM once implemented in src/langgraphagenticai/llm/
            # obj_llm = GroqLLM(user_control_input=user_input)
            st.info(f"Received message: {user_msg} (GroqLLM is not implemented yet.)")
        except Exception as e:
            st.error(f"Error: Exception occurred - {e}")
            return
