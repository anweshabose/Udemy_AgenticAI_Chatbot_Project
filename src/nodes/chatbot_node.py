from src.state.state import State

class BasicChatbot:
    """Basic Chatbot login implementation"""

    def __init__(self, model):
        self.llm = model

    def process(self, state:State)->dict:
        """Process the input state and generate a chatbot response"""
        result = self.llm.invoke(state["messages"])
        return {"messages":result}