from typing_extensions import TypedDict

from pydantic import BaseModel,Field

from langgraph.graph.message import add_messages


class State(TypedDict):
    ''' 
    it is used for define data type of input and output
 in the langgraph   
    '''





