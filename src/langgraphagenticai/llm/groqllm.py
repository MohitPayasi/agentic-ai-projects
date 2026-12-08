import os
import streamlit as st
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_control_input):
        self.user_control_input=user_control_input

    def get_llm_model(self):
        try:
            groq_api_key=self.user_control_input['groq_api_key']
            selected_groq_model=self.user_comyrol_input['selected_groq_model']
            if groq_api_key=='' and os.environ['groq_api_key']=='':
                st.error('please enter groq api key')
            llm=ChatGroq(api_key=groq_api_key, model_name=selected_groq_model)
        except Exception as e:
            raise ValueError ('enter valid infor')
        return llm































































































