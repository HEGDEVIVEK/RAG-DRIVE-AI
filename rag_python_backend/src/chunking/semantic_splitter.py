from langchain_experimental.text_splitter import SemanticChunker
from src.clients.openai import embedding_model

text_splitter = SemanticChunker(
    embeddings=embedding_model,
    buffer_size=0,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=70
)


def create_semantic_chunks(extracted_sections, file_id, owner, filename, mimetype):

    chunks = []

    for section in extracted_sections:
        text_chunks = text_splitter.split_text(section["text"])

        for text_chunk in text_chunks:
            chunks.append({
                "text": text_chunk,
                "metadata": {
                    **section["metadata"],
                    "owner": owner,
                    "fileId": file_id,
                    "filename": filename,
                    "mimetype": mimetype,
                    "chunkIndex": len(chunks)
                }
            })

    return chunks