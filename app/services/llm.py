from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

from app.config import Config

class LLM:
    def __init__(self):
        self.model = ChatGoogleGenerativeAI(
            model = Config.GEMINI_MODEL,
            max_retries = 2,
            temperature = 1,
            google_api_key = Config.GOOGLE_API_KEY
        )
        self.prompt = ChatPromptTemplate.from_messages([
            ("system","You are a Good Human"),
            ('human','{question}')
        ])
        self.parser = StrOutputParser()
        self.chain =  self.prompt | self.model | self.parser
    def generate(self, question : str ):
        return self.chain.invoke({
            "question" : question
        })
        