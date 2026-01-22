from langchain_community.chat_models import ChatOllama
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

def ask_question(user_id: str, query: str) -> str:
    # 1️⃣ Load embeddings
    embeddings = OllamaEmbeddings(model="deepseek-r1:1.5b")

    # 2️⃣ Load vector store
    vectorstore = FAISS.load_local(
        f"vectors/{user_id}",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # 3️⃣ Load LLM
    llm = ChatOllama(
        model="deepseek-r1:1.5b",
        temperature=0.2
    )

    # 4️⃣ Prompt (LCEL-compatible with context)
    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a helpful assistant. Answer the question using ONLY the provided context. "
         "If the answer is not present in the context, say you don't know.\\n\\n"
         "Context: {context}"),
        ("human", "{input}")
    ])

    # 5️⃣ Create document-combining chain
    document_chain = create_stuff_documents_chain(
        llm=llm,
        prompt=prompt
    )

    # 6️⃣ Create retrieval chain (LCEL)
    retrieval_chain = create_retrieval_chain(
        retriever=retriever,
        combine_docs_chain=document_chain
    )

    # 7️⃣ Invoke chain
    response = retrieval_chain.invoke({"input": query})

    return response["answer"]
