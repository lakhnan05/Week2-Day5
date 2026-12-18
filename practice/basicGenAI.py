import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from dotenv import load_dotenv 

#----load env
load_dotenv()

#----setup model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, api_key=os.getenv("OPENAI_API_KEY"))

print ("LLM Successfully Initiated")

#-----define prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert checf. Create a quick, 3-step recipe using incgredient provided by the user"),
    ("user", "I want to cook something using: {ingredient}")
])

formatted_prompt = prompt_template.format_messages(ingredient="Eggs")
print("\n----Formatted prompt Look----\n")
print(formatted_prompt)

#-----create chain (langchainExpressionLanguage(LCEL))
chain =prompt_template | llm | StrOutputParser()


#------run the chain using invoke
# print("\nSending Request to AI chef\n")
# response = chain.invoke({"ingredient":"Eggs"})

# print("-" * 5 + " AI Response " + "-" * 5)
# print(response)


#----run the chain using invoke with stream

print("\nAI Chef is thinking..\n")

#.stream returns a generator that yields chuncks of text as they arrive

for chunk in chain.stream({"ingredient":"Eggs"}):
    print(chunk, end="", flush=True)

print ("\n\n--------Finished Streaming--------")





