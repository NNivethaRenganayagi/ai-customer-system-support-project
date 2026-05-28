import os

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader

VECTOR_DB_PATH = "faiss_index"

embedding_model = None


def get_embedding_model():

    global embedding_model

    if embedding_model is None:

        embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    return embedding_model


def load_documents():

    documents = []

    knowledge_path = "knowledge_base"

    if not os.path.exists(knowledge_path):
        os.makedirs(knowledge_path)

    for file in os.listdir(knowledge_path):

        file_path = os.path.join(
            knowledge_path,
            file
        )

        try:

            if file.endswith(".pdf"):

                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())

            elif file.endswith(".txt"):

                loader = TextLoader(file_path)
                documents.extend(loader.load())

        except Exception as e:

            print(f"Error loading {file}: {e}")

    return documents


def save_vector_store():

    documents = load_documents()

    if not documents:

        print("No documents found")
        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.split_documents(
        documents
    )

    vectorstore = FAISS.from_documents(
        split_docs,
        get_embedding_model()
    )

    vectorstore.save_local(
        VECTOR_DB_PATH
    )

    print("FAISS index saved")


def retrieve_context(query):

    if not os.path.exists(VECTOR_DB_PATH):

        print("FAISS index not found")
        return ""

    try:

        vectorstore = FAISS.load_local(
            VECTOR_DB_PATH,
            get_embedding_model(),
            allow_dangerous_deserialization=True
        )

        docs = vectorstore.similarity_search(
            query,
            k=3
        )

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

        return context

    except Exception as e:

        print(f"Retriever error: {e}")
        return ""