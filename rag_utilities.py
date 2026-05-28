import os
from dotenv import load_dotenv

from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA


#LOAD THE ENV VARIABLES
load_dotenv()


working_dir = os.path.dirname(os.path.abspath(__file__))
#__file__  give your current python file path
#os.path.abspath = gives the absolute path of the file
#os.path.dirname = gives the directory name of the file meanign remove the file name and give the path of the directory
#load the embedding model

embedding = HuggingFaceEmbeddings()

#load the llm

llm = ChatGroq(
    model = "llama-3.1-8b-instant",
    temperature = 0.25
)


def doc_ingestion(file_name):
    #load the pdf document
    loader = UnstructuredPDFLoader(f"{working_dir}/{file_name}")
    documents = loader.load()

    #split the text into chunks for embedding
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    texts = text_splitter.split_documents(documents)

    #store the document chunks in a chromadb
    vectordb = Chroma.from_documents(
        documents=texts,
        embedding=embedding,
        persist_directory=f"{working_dir}/chroma_db"
    )

    return 0



def question_answering(query):
    #load/link to the chromadb
    vectordb = Chroma(
        persist_directory=f"{working_dir}/chroma_db",
        embedding_function=embedding
    )

    #create a retriever for the document search
    retriever = vectordb.as_retriever()

    #create a RetrievalQA chain
    qa_chain=RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )

    response = qa_chain.invoke({"query": query})
    answer = response["result"]

    return answer