from langchain_core.tools import tool
from rag.search import search_law, search_judgments, format_law, format_judgments



@tool(parse_docstring=True)
def find_law(query : str) -> str:
    """Search Polish rent law: Civil Code art. 659 - 692 and 385[1] - 385[3] and Tenant Protection Act. Use it when a legal basis is needed
        
        Args:
            query: short, legal topic in Polish, for example "zwrot kaucji" or "wypowiedzenie umowy najmu"
    """
    return format_law(search_law(query))

@tool(parse_docstring=True)
def find_judgments(query : str) -> str:
    """Search Polish district court judgments in residential lease cases. Results have court, case number and date.
        Use it to show how courts decided in similar cases. Use together with find_law.
        
        Args:
            query: short, legal topic in Polish, for example "zwrot kaucji" or "wypowiedzenie umowy najmu"
    """
    return format_judgments(search_judgments(query))

