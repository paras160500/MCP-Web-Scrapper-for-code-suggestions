import trafilatura
import os  
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()


def clean_html_to_text(html):
    try:
        extracted = trafilatura.extract(
            html, 
            include_comments=False,
            include_tables=False,
            favor_recall=False 
        )
        if extracted:
            return extracted
    except Exception as e:
        raise e 
    

def get_response_from_llm(user_prompt , system_prompt):
    groq_api = os.getenv("groq_api")
    client = Groq(api_key=groq_api)
    chat_completion = client.chat.completions.create(
        messages=[
            {'role' : 'system' , 'content' : system_prompt},
            {'role' : 'user' , 'content' : user_prompt}
        ],
        model = 'openai/gpt-oss-20b'
    )
    return chat_completion.choices[0].message.content

