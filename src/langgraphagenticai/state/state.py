from typing_extensions import TypedDict
from pydantic import BaseModel,Field
from typing import Annotated,List
from langgraph.graph.message import add_messages
class State(TypedDict):
    '''  represent the structure of the state used in graph
    it is used for define data type of input and output
 in the langgraph. 
    '''
    messages:Annotated[List,add_messages]
    







