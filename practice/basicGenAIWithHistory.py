import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from dotenv import load_dotenv 

#----load env
load_dotenv()

#----setup model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, api_key=os.getenv("OPENAI_API_KEY"))

print ("LLM Successfully Initiated")

#-----define prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert chef. Create a quick, 3-step recipe using ingredients provided by the user."),
    MessagesPlaceholder("chat_history"),
    ("user", "I want to cook something using: {ingredient}")
])

formatted_prompt = prompt_template.format_messages(
    ingredient="Eggs",
    chat_history=[]
)
print("\n----Formatted prompt Look----\n")
print(formatted_prompt)

#-----create chain (langchainExpressionLanguage(LCEL))
chain =prompt_template | llm | StrOutputParser()

store ={}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

conversational_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="ingredient",
    history_messages_key="chat_history"
)

#------run the chain using invoke
print("\nAI chef Ready (Type 'exit or 'quit' to stop)\n")

config = {"configurable": {"session_id": "user_cooking_session"}}

while True:
    user_input = input("You: ")
    if(user_input.lower() in ["exit", "quit"]):
        print("good Bye)")
        break

    print ("Chef: ", end="", flush=True)

    for chunk in conversational_chain.stream(
        {"ingredient": user_input},
        config=config
    ):
        print(chunk, end="", flush=True)





