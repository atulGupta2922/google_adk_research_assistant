import wikipedia
import arxiv


def wikipedia_tool(query: str) -> str:
    """
    Search Wikipedia for the given query topic and return a summary,
    
    :param query: query on a specific topic given my the user
    :type query: str
    :return: summary on the given topic of query
    :rtype: str
    """
    try:
        summary = wikipedia.summary(query)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f'The given query {query} is ambiguous, please be more specific {e.options[:3]}'
    except wikipedia.exceptions.PageError as e:
        return f'Sorry, I couldn\'t find a wikipedia page for the given query: {query}'
    except Exception as e:
        return f'An unexpected error has occurred while searching wikipedia: {e}'
    
def arxiv_tool(query: str) -> str:
    """
    Based on the given topic of the query, performs a search for academic paper from ArXiv repository
    
    :param query: query on a specific topic given my the user
    :type query: str
    :return: returns academic paper(s) on the given topic of the query if it exists
    :rtype: str
    """
    try:
        client = arxiv.Client()
        search = arxiv.Search(
            query=query,
            max_results=2,
            sort_by=arxiv.SortCriterion.Relevance
        )
        results = []
        for result in client.results(search):
            results.append(f"Title: {result.title}\nSummary: {result.summary}\nURL:{result.entry_id}")
        if not results:
            return f"No academic papers found on arXiv for the query '{query}'."
        
        return "\n---\n".join(results)
    except Exception as e:
        return f"An unexpected error has occurred while searching ArXiv: {e}"

def report_writer_tool(content: str, filename: str) -> str:
    """
    Writes the given content to a local file. Appends if the file already exists.

    Args:
        content (str): The text content to write to the file.
        filename (str): The name of the file to save the content in (e.g., 'report.txt').
    """
    try:
        # Use 'a' for append mode. This will create the file if it doesn't exist,
        # or add to the end of it if it does.
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(content + "\n")
        return f"Successfully appended content to {filename}."
    except Exception as e:
        return f"An error occurred while writing to file: {e}"
