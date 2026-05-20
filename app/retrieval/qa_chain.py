from dotenv import load_dotenv

from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq

from app.retrieval.retriever import get_retriever

load_dotenv()


llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0
)


def get_qa_chain():

    retriever = get_retriever()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )

    return qa_chain