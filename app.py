from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

print("Loading vector database...")
embeddings = OpenAIEmbeddings()
db = FAISS.load_local("faiss_index", embeddings)

llm = ChatOpenAI(temperature=0)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=db.as_retriever()
)

print("🤖 PDF RAG Chatbot ready!")
print("Type 'exit' to quit\n")

while True:
    query = input("Ask a question: ")
    if query.lower() == "exit":
        break
    answer = qa_chain.run(query)
    print("\nAnswer:", answer, "\n")
