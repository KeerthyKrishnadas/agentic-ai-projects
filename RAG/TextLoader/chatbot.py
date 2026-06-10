import dotenv

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

dotenv.load_dotenv()
model = ChatGroq(model = "llama-3.3-70b-versatile")

prompt = PromptTemplate(
    template = "Write an essay about Computer Vision",
    input_variables = []
)

parser = StrOutputParser()
chain = prompt | model | parser
response = chain.invoke({})
print(response)