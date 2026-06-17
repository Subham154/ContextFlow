from langchain_chroma import Chroma
from langchain_core.documents import Document


def create_vector_store(chunks, embedding_model):

    documents = []

    for i, chunk in enumerate(chunks):

        document = Document(
            page_content=chunk,
            metadata={"chunk_id": i + 1}
        )

        documents.append(document)

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory="./chroma_db"
    )

    return vector_store