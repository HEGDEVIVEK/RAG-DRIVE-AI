from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

# Embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small",
    dimensions=1536,
    max_retries=3,
    request_timeout=30
)


# LLM model
llm_model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    max_retries=3,
    timeout=30
)



def create_embedding_chunks(chunks):

    if not chunks:
        return []

    texts = []

    for chunk in chunks:
        texts.append(chunk["text"])

    vectors = embedding_model.embed_documents(texts)

    for index, chunk in enumerate(chunks):

        chunk["embedding"] = vectors[index]
        chunk["embeddingModel"] = embedding_model.model
    return chunks


def create_embedding_question(question):

    return embedding_model.embed_query(question)