
import streamlit as st
import os
from src.langgraphagenticai.ui.uiconfig import Config
class loadstreamlitui:
    def __init__(self):
        self.config=Config()
        self.user_controls={}

    def load_streamlit_ui(self):
        st.set_page_config(page_title=self.config.get_page_title(),layout='wide')
        st.header(self.config.get_page_title())
        with st.sidebar:
            llm_options=self.config.get_llm_options()
            usecase_options= self.config.get_usecase_options()
            st.user_controls['SelectedLLM']=st.selectbox("Select LLM",options=llm_options)
            st.user_controls['SelectedUsecase']=st.selectbox("Select Usecase",options=usecase_options)
            if self.user_controls['SelectedLLM']=='Groq':
                model_options= st.config.get_groq_model_options()
                self.user_controls['selected_groq_model']= st.selectbox('select model', model_options)
                self.user_controls['groq_api_key']=st.session_state['groq_api_key']=st.text_input('api-key',type='password')
                if not self.user_controls['groq_api_key']:
                    st.warning("Please provide api key")
                    
            self.user_controls['Selected_Usecase']=st.selectbox("Select Usecase",options=usecase_options)


        return self.user_controls
        
            
            

    