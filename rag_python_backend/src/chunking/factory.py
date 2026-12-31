from src.chunking.recursive_splitter import create_recursive_chunks
from src.chunking.semantic_splitter import create_semantic_chunks
from src.chunking.parent_child_splitter import create_parent_child_chunks



def get_chunker(strategy):

    chunkers = {
        "recursive": create_recursive_chunks,
        "semantic": create_semantic_chunks,
        "parent_child": create_parent_child_chunks
    }


    if strategy not in chunkers:
        raise ValueError("f Invalid chunking strategy : {strategy}")

    return chunkers[strategy]


