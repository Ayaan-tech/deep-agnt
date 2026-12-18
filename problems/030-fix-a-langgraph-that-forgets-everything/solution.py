import operator
from typing import Annotated , TypedDict
from langgraph.graph import END, START, StateGraph

class State(TypedDict):
    findings: Annotated[list, operator.add]
    steps: Annotated[int, operator.add]
