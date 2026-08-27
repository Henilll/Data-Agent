from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


def pick_llm(Level:str):
    """
    Function to pick the appropriate LLM based on the level of the query.
    
    Args:
        Level (str): The level of the query, can be "simple" or "complex".
        
    Returns:
        str: The name of the LLM to be used.
    """
    if Level.lower() == "low":
        llm=ChatGroq(model="openai/gpt-oss-20b",temperature=0.0)
    elif Level.lower() == "medium":
        llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0.0)
    elif Level.lower() == "high":
        llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0.0)
    else:
        raise ValueError("Invalid level provided. Please use 'simple' or 'complex'.")

    return llm


# llm_obj=pick_llm("low")
# llm_obj_high=pick_llm("high")

# print(llm_obj.invoke("What is the capital of France?"))
