from datetime import datetime
from langchain_core.tools import tool
from langchain_community.tools import WikipediaQueryRun , ArxivQueryRun
from langchain_community.utilities import WikipediaAPIWrapper ,ArxivAPIWrapper
import requests
#1 datetime tool
@tool
def get_current_datetime()->str :
    """
    Returns the current date and time.
    use this when user ask about current current data, current time ,or
    what day or year it is currently.
    """ 
    now = datetime.now()
    return f"The current data and time is : {now.strftime('%Y-%m-%d %H:%M:%S')}"


# 2 Calculator tool
@tool 
def calculate_expression(expression:str)->str : 
    """Evaluates the standard mathematical operations 
    Input should be a standard string like '2+2'
    Returns the Evaluated Results
    """

    try :
        cleaned_exp = expression.replace('^','**')

        allowes_chars = "0123456789+-*/().** "

        if not all(char in allowes_chars for char in cleaned_exp) : 
            return "Error: Invalid characters in mathematical expression."
        
        result = eval(cleaned_exp,{"__builtins__":None},{})
        return f"Result : {result}"
    except Exception as e :
        return f"Error evaluating expression: {str(e)}"
    

# 4 Arxiv search tool 
# instantiating the langchain arxiv runner to fetch the research paper 

arxiv_wrapper = ArxivAPIWrapper(top_k_results=2,doc_content_chars_max=1000)
arxiv_tool = ArxivQueryRun(api_wrapper=arxiv_wrapper)
arxiv_tool.name =  "arxiv_research_search"
arxiv_tool.description = "Useful for searching academic pre-prints, technical research papers, computer science abstracts, and cutting-edge machine learning research."


# 5 Wikipedia Tool 

wiki_wrapper = WikipediaAPIWrapper(top_k_results=2,doc_content_chars_max=1000)
wikipedia_tool = WikipediaQueryRun(api_wrapper=wiki_wrapper)
wikipedia_tool.name = "Wikipedia_Search"
wikipedia_tool.description = "A wrapper around Wikipedia. Useful for looking up general factual data, historical timelines, and encyclopedic overviews."

# 3.Dictionary Tools

# def dictionary_lookup(word:str)->str: 
@tool 
def dictionary_lookup(word:str)->str : 
    """Provides semantic definitions and context for words by querying a live API.
    Use this when a user asks for the meaning, definition, or explanation of a specific vocabulary word."""

    word_clean = word.strip().lower()
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word_clean}"

    try : 
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            # Extract the first definition from the JSON structure
            meanings = data[0]['meanings']
            first_definition = meanings[0]['definitions'][0]['definition']
            return f"Word: '{word_clean}' -> Definition: {first_definition}"
        
        # If the word is not found in the dictionary
        elif response.status_code == 404:
            return f"Word: '{word_clean}' -> Error: Word not found in the dictionary."
            
        else:
            return f"Word: '{word_clean}' -> Error: Unable to fetch definition (Status code: {response.status_code})."

    except requests.exceptions.RequestException as e:
        return f"Word: '{word_clean}' -> Connection Error: {str(e)}"


agent_tools = [
    get_current_datetime,
    calculate_expression,
    dictionary_lookup ,
    wikipedia_tool,
    arxiv_tool
]