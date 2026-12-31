from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

# Embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small",
    dimensions=1536,
)


# LLM model
llm_model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
)



def create_embedding_chunks(chunks):

    for chunk in chunks:

        vectors = embedding_model.embed_documents(
            [chunk["text"]]
        )

        chunk["embedding"] = vectors[0]
        chunk["embeddingModel"] = embedding_model.model

    return chunks


def create_embedding_question(question):

    return embedding_model.embed_query(question)