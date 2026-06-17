import streamlit as st
from pypdf import PdfReader
from utils.pdf_loader import load_pdf
from utils.chunker import split_text_into_chunks
from utils.embeddings import get_embedding_model
from utils.vector_store import create_vector_store
from utils.retriever import retrieve_relevant_chunks
from utils.llm import get_llm
from utils.qa_chain import build_prompt
st.set_page_config(
    page_title="ContextFlow",
    page_icon="🧠",
    layout="wide"
)

st.title("ContextFlow")
st.caption("AI-powered Document Intelligence Platform")

with st.sidebar:
    st.header("📁 Documents")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type="pdf"
    )

    st.divider()

    st.subheader("Pipeline Status")
    st.write("✅ App started")
    st.write("✅ PDF upload ready")
    st.write("⬜ Text extraction")
    st.write("⬜ Chunking")
    st.write("⬜ Embeddings")
    st.write("⬜ Vector search")
    st.write("⬜ AI answer")


text = ""
page_count = 0
word_count = 0
character_count = 0
chunk_count = 0
embedding_status = "Not created"
vector_store_status = "Not created"
retrieved_docs = []

if uploaded_file is not None:

    text, page_count, word_count, character_count = load_pdf(uploaded_file)
    chunks = split_text_into_chunks(text)
    chunk_count = len(chunks)
    embedding_model = get_embedding_model()
    embedding_status = "Ready"
    vector_store = create_vector_store(chunks, embedding_model)
    vector_store_status = "Ready"
    llm = get_llm()


top_left, top_right = st.columns([2, 1])

with top_left:
    with st.container(border=True):
        st.subheader("💬 Workspace")

        if uploaded_file is None:
            st.info("Upload a PDF from the sidebar to begin.")
        else:
            st.success(f"Loaded: {uploaded_file.name}")
            st.text_area(
                "Extracted Text Preview",
                text[:3000],
                height=300
            )

with top_right:
    with st.container(border=True):
        st.subheader("📊 Document Stats")

        st.metric("Pages", page_count)
        st.metric("Words", word_count)
        st.metric("Characters", character_count)
        st.metric("Chunks", chunk_count)
        st.write(f"Embedding Model: {embedding_status}")
        st.write(f"Vector Store: {vector_store_status}")

st.divider()

with st.container(border=True):
    st.subheader("🧠 Document Intelligence")

    if uploaded_file is None:
        st.write("After uploading a document, this section will show chunks, embeddings, and AI-powered retrieval.")
    else:

        st.success("Chunking complete.")

        with st.expander("Preview document chunks"):

            for i, chunk in enumerate(chunks[:5]):

                st.markdown(f"**Chunk {i + 1}**")

                st.write(chunk[:500])

                st.divider()

        st.divider()

        # st.subheader("🔎 Semantic Search")

        # query = st.text_input("Ask a search question about the document")

        # if query and vector_store_status == "Ready":

        #     retrieved_docs = retrieve_relevant_chunks(vector_store, query)

        #     st.success("Relevant chunks found.")

        #     for i, doc in enumerate(retrieved_docs):
        #         st.markdown(f"**Result {i + 1}**")
        #         st.write(doc.page_content[:700])
        #         st.write(f"Chunk ID: {doc.metadata['chunk_id']}")
        #         st.divider()
        # st.divider()

        st.subheader("💬 Chat with Document")

        question = st.text_input(
            "Ask anything about this document",
            key="chat_question"
        )
        if question:
            retrieved_docs = retrieve_relevant_chunks(
                vector_store,
                question
            )
            context = "\n\n".join(
                [doc.page_content for doc in retrieved_docs]
            )

            prompt = build_prompt(
                context,
                question
            )

            response = llm.invoke(prompt)

            st.success("AI Answer")

            st.write(response.content)