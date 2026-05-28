import os
import streamlit as st
from rag_utilities import doc_ingestion, question_answering

st.set_page_config(
    page_title="Document Question Answering Chatbot",
    page_icon="📚",
    layout="centered"
)

st.title("Document Question Answering Chatbot")

working_dir = os.path.dirname(os.path.abspath(__file__))

if "document_ingested" not in st.session_state:
    st.session_state.document_ingested = False

upload_file = st.file_uploader("Upload a PDF document", type=["pdf"])

if upload_file is not None:
    file_path = f"{working_dir}/{upload_file.name}"

    with open(file_path, "wb") as f:
        f.write(upload_file.getbuffer())

    st.success("File uploaded successfully!")

    if st.button("Ingest Document"):
        with st.spinner("Ingesting document..."):
            doc_ingestion(upload_file.name)

        st.session_state.document_ingested = True
        st.success("Document ingested successfully!")

if st.session_state.document_ingested:
    query = st.chat_input("Ask a question about the document:")

    if query:
        with st.spinner("Generating answer..."):
            answer = question_answering(query)

        st.markdown(f"**Answer:** {answer}")
else:
    st.info("Please upload and ingest a document before asking questions.")