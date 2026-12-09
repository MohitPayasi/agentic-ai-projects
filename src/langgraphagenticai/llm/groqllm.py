import os
import streamlit as st
from langchain_groq import ChatGroq


class GroqLLM:
    def __init__(self, user_control_input):
        self.user_control_input = user_control_input

    def get_llm_model(self):
        try:
            groq_api_key = self.user_control_input.get('groq_api_key', '')
            selected_groq_model = self.user_control_input['selected_groq_model']
            env_api_key = os.environ.get('GROQ_API_KEY') or os.environ.get('groq_api_key', '')

            if not groq_api_key and not env_api_key:
                st.error('Please enter Groq API key')
                return None

            api_key = groq_api_key or env_api_key
            llm = ChatGroq(api_key=api_key, model=selected_groq_model)
        except Exception as e:
            raise ValueError(f"Error occurred with Exception: {e}")
        return llm
