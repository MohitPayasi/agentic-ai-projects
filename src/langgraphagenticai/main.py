import streamlit as st

from src.langgraphagenticai.ui.streamlitui.loadui import  loadstreamlitui



def load_langgraph_agentiai_app():
    """
   Loading the LangGraph Agent AI app into the Streamlit UI
   This function inalizee ie i thnitial UI for te alization of the appy.iti 

    """
    #LOAD UI

    UI= loadstreamlitui()
    user_input= UI.load_streamlit_ui()
    if not user_input:
        st.error('Failed to load user input from the UI')
        return None
    user_msg= st.chat_input('enter your messages')
    if user_msg:
        try:
            obj_llm= GroqLLM(user_control_input=user_input)








