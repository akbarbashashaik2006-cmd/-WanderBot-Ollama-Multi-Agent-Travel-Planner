from langchain_community.tools import DuckDuckGoSearchRun

def tavily_search(query):
    try:
        search = DuckDuckGoSearchRun()
        result = search.invoke(query)
        # DuckDuckGoSearchRun returns a string
        return result[:1000] if len(result) > 1000 else result
    except Exception as e:
        return f"Could not perform search: {str(e)}"
