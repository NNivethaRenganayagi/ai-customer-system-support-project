import os

from pypdf import PdfReader

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_community.vectorstores import (
    FAISS
)

from langchain_huggingface import (
    HuggingFaceEmbeddings
)


# EMBEDDINGS MODEL
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

VECTOR_DB_PATH = "vector_store/faiss_index"


# READ TXT FILE
def read_txt_file(path):

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# READ PDF FILE
def read_pdf_file(path):

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:

            text += extracted + "\n"

    return text


# LOAD DOCUMENTS
def load_documents():

    documents = []

    folder = "knowledge_base"

    if not os.path.exists(folder):

        os.makedirs(folder)

    for filename in os.listdir(folder):

        path = os.path.join(
            folder,
            filename
        )

        if filename.endswith(".txt"):

            documents.append(
                read_txt_file(path)
            )

        elif filename.endswith(".pdf"):

            documents.append(
                read_pdf_file(path)
            )

    return documents


# BUILD VECTOR STORE
def build_vector_store():

    docs = load_documents()

    if not docs:

        docs = [
            "Refunds are available within 7 days.",
            "Critical outages are escalated immediately.",
            "Security breaches require human review."
        ]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.create_documents(
        docs
    )

    vectorstore = FAISS.from_documents(
        split_docs,
        embeddings
    )

    return vectorstore


# SAVE VECTOR STORE
def save_vector_store():

    vectorstore = build_vector_store()

    os.makedirs(
        "vector_store",
        exist_ok=True
    )

    vectorstore.save_local(
        VECTOR_DB_PATH
    )


# LOAD VECTOR STORE
def load_vector_store():

    if not os.path.exists(VECTOR_DB_PATH):

        save_vector_store()

    vectorstore = FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


# RETRIEVE CONTEXT
def retrieve_context(query):

    vectorstore = load_vector_store()

    docs = vectorstore.similarity_search(
        query,
        k=2
    )

    return "\n".join([
        doc.page_content
        for doc in docs
    ])