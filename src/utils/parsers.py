from langchain_core.outputs import LLMResult

def extract_text(response) -> str:
    """Extract plain text content from LangChain responses."""
    
    if hasattr(response, "content"):
        return response.content

    if isinstance(response, LLMResult):
        return response.generations[0][0].text

    return str(response)
