from src.langgraphagenticai.state.state import State
class chatbot_with_tool_node:
    """ chatbot with tool node logic implementation """
    def __init__(self,llm):
        self.llm=llm
    def process(self,state:State)->dict:
        '''
        Process the input state and generate a responce with tool integration
        '''
        user_input=state['messages'][-1] if state['messages'] else ""
        llm_responce= self.llm.invoke([{"role":'user',"content":user_input}])

        tools_response=f'tool integration for :{user_input}'

        return {'messages':[llm_responce,tools_response]}
    def create_chat_bot(self, tools):
        """ Return a chatbot node function"""
        llm_with_tools= self.llm.bind_tools(tools)

        def chat_bot_node(state:State):
            """Chat bot logic for processing the input state and returning a response"""

            return {'messages':[llm_with_tools.invoke(state['messages'])]}
        return chat_bot_node





































