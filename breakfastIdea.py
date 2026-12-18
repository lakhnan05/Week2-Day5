from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os


load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=os.getenv("OPENAI_API_KEY"))

#-----define prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", 
     "You are a Nutrition expert who guides people wih healthy foods. Suggest exactly 5 health breakfast ideas"
     "numbered 1 through 5, one idea per line, with no preamble."
     "Keep each idea at 30 characters or fewer"
     )
])

#-----create chain (langchainExpressionLanguage(LCEL))
chain =prompt_template | llm | StrOutputParser()

for chunk in chain.stream({}):
    print(chunk, end="", flush=True)