


from src.langgraphagenticai.state.state import State

class basic_chatbot_node:
    """Basic chatbot node logic implementation"""
    def __init__(self,llm):
        self.llm=llm


    def process(self,state:State)->dict:

        

        return {'messages':self.llm.invoke(state['messages'])}

        
























