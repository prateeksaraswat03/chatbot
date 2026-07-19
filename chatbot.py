from langchain_groq import  ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
 
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.5
)

chat_history=[
    SystemMessage(content="You are a helpful Ai assistant")
]
while True: 
    user_input=input('you:')
    
    if user_input=='exit':
        break
    chat_history.append(HumanMessage(content=user_input))
    result=llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print('Bot:',result.content)
print(chat_history)    