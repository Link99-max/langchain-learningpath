from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Create a prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Explain the importance of LangChain in building AI agents.")
])

# Initialize model
model = ChatAnthropic(model="claude-3-haiku-20240307", temperature=0.7)

# Create a simple chain using LCEL (LangChain Expression Language)
chain = prompt | model

# Invoke the chain
response = chain.invoke({})

print("Response from Claude:")
print(response.content)