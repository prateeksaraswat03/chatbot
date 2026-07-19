from langchain_groq import  ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
 
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.5
)