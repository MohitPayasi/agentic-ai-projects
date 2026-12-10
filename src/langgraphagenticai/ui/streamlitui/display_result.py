import streamlit as st
from langchain_core.messages import AIMessage, ToolMessage


class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message

        if usecase == "Basic Chatbot":
            with st.chat_message("user"):
                st.write(user_message)

            for event in graph.stream({'messages': ("user", user_message)}):
                for value in event.values():
                    msg = value['messages']
                    if isinstance(msg, list):
                        msg = msg[-1]
                    with st.chat_message("assistant"):
                        st.write(msg.content)

        elif usecase == "CHATBOT WITH WEB":
            with st.chat_message("user"):
                st.write(user_message)

            for event in graph.stream({'messages': ("user", user_message)}):
                for value in event.values():
                    msgs = value.get('messages', [])
                    if not isinstance(msgs, list):
                        msgs = [msgs]
                    for message in msgs:
                        if isinstance(message, ToolMessage):
                            with st.chat_message("assistant"):
                                st.write("Tool Call Start")
                                st.write(message.content)
                                st.write("Tool Call End")
                        elif isinstance(message, AIMessage) and message.content:
                            with st.chat_message("assistant"):
                                st.write(message.content)
