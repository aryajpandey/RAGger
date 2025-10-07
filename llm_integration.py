import os
from openai import OpenAI


client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def get_llm_summary(query, search_results):
    """
    Generates a summary of search results using an LLM.
    """
    
    snippets_text = "\n\n".join(search_results)

    prompt = f"""
    Original query: {query}
    
    Relevant code snippets:
    {snippets_text}
    
    Please summarize these snippets in relation to the original query.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant that summarizes code."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred while contacting the LLM: {e}"
