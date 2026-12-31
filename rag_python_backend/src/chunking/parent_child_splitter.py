from bson import ObjectId
from langchain_experimental.text_splitter import SemanticChunker
from src.clients.openai import embedding_model


parent_semantic_splitter = SemanticChunker(
    embeddings=embedding_model,
    buffer_size=0,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=50
)

child_semantic_splitter = SemanticChunker(
    embeddings=embedding_model,
    buffer_size=0,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=50
)


def create_parent_child_chunks(extracted_sections, file_id, owner, filename, mimetype):

    parents = []
    children= []


    for section in extracted_sections:

        parent_texts = parent_semantic_splitter.split_text(section["text"].strip())

        for parent_text in parent_texts:

            parent_text = parent_text.strip()

            if not parent_text:
                continue

            parent_id = ObjectId()

            parent = {
                "_id" : parent_id,
                "text" : parent_text,
                "metadata" : {
                    **section["metadata"],
                    "owner" : owner,
                    "fileId" : file_id,
                    "filename" : filename,
                    "mimetype" : mimetype,
                    "parentIndex" : len(parents)
                }
            }

            parents.append(parent)

            child_texts = child_semantic_splitter.split_text(parent_text)

            for child_text in child_texts:

                child_text = child_text.strip()

                if not child_text:
                    continue

                child = {
                    "text" : child_text,
                    "metadata" : {
                        **parent["metadata"],
                        "parentId" : str(parent_id),
                        "chunkIndex" : len(children)
                    }
                }

                children.append(child)

    return parents, children