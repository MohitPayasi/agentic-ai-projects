import os
import streamlit as st
from src.langgraphagenticai.ui.uiconfig import Config


class loadstreamlitui:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title=self.config.get_page_title(), layout='wide')
        st.header(self.config.get_page_title())

        with st.sidebar:
            llm_options = self.config.get_llm_option()
            usecase_options = self.config.get_usecase_options()

            self.user_controls['SelectedLLM'] = st.selectbox("Select LLM", options=llm_options)

            if self.user_controls['SelectedLLM'] == 'Groq':
                model_options = self.config.get_groqmodel_options()
                self.user_controls['selected_groq_model'] = st.selectbox('select model', model_options)
                self.user_controls['groq_api_key'] = st.session_state['groq_api_key'] = st.text_input(
                    'api-key', type='password'
                )
                if not self.user_controls['groq_api_key']:
                    st.warning("Please provide api key")

            self.user_controls['Selected_Usecase'] = st.selectbox("Select Usecase", options=usecase_options)
            if self.user_controls['Selected_Usecase'] == 'CHATBOT WITH WEB' or  self.user_controls['Selected_Usecase'] == 'AI NEWS':
                self.user_controls['TAVELY_API_KEY'] = st.session_state['TAVELY_API_KEY'] = st.text_input(
                    'Tavely API Key', type='password'
                )
                if not self.user_controls['TAVELY_API_KEY']:
                    st.warning("Please provide Tavely API Key")
                else:
                    os.environ["TAVILY_API_KEY"] = self.user_controls['TAVELY_API_KEY']
            if self.user_controls['Selected_Usecase']=='AI NEWS':
                st.subheader('AI news explorer')
                with st.sidebar:
                    time_frame= st.selectbox('Select Time Frame',['Daily','Weekly','Monthly'], index=0)
                if st.button('Fetch latest News',use_container_width=True):
                    st.session_state.IsFetchButtonClicked = True
                    st.session_state.timeframe=time_frame
                

        return self.user_controls
