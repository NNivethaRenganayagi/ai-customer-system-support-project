import os

from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader
)

from langchain_openai import OpenAIEmbeddings

from langchain_text_splitters import RecursiveCharacterTextSplitter


DB_PATH = "faiss_index"
KB_FOLDER = "knowledge_base"


# =====================================================
# LOAD DOCUMENTS
# =====================================================

def load_documents():

    documents = []

    if not os.path.exists(KB_FOLDER):

        os.makedirs(KB_FOLDER)

    files = os.listdir(KB_FOLDER)

    for file in files:

        path = os.path.join(
            KB_FOLDER,
            file
        )

        try:

            if file.endswith(".txt"):

                loader = TextLoader(path)

            elif file.endswith(".pdf"):

                loader = PyPDFLoader(path)

            else:

                continue

            docs = loader.load()

            documents.extend(docs)

        except Exception as e:

            print(
                f"Error loading {file}: {e}"
            )

    return documents


# =====================================================
# CREATE VECTOR STORE
# =====================================================

def save_vector_store():

    documents = load_documents()

    if not documents:

        print(
            "No documents found"
        )

        return None

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.split_documents(
        documents
    )

    embeddings = OpenAIEmbeddings()

    vectorstore = FAISS.from_documents(
        split_docs,
        embeddings
    )

    vectorstore.save_local(
        DB_PATH
    )

    print(
        "FAISS index saved successfully"
    )

    return vectorstore


# =====================================================
# LOAD VECTOR STORE
# =====================================================

def load_vector_store():

    embeddings = OpenAIEmbeddings()

    if not os.path.exists(DB_PATH):

        return save_vector_store()

    return FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )


# =====================================================
# RETRIEVE CONTEXT
# =====================================================

def retrieve_context(query):

    vectorstore = load_vector_store()

    if vectorstore is None:

        return ""

    docs = vectorstore.similarity_search(
        query,
        k=3
    )

    context = "\n\n".join([
        doc.page_content
        for doc in docs
    ])

    return context