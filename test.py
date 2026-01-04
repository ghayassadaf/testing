from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
print("SECRET_KEY:", os.getenv("SECRET_KEY"))
print("DATABASE_URL:", os.getenv("DATABASE_URL"))
print("DEBUG:", os.getenv("DEBUG"))
print("API_KEY:", os.getenv("API_KEY"))
print("PORT:", os.getenv("PORT"))
print("HOST:", os.getenv("HOST"))   

from deepseek import DeepSeekClient

#client = DeepSeekClient(api_key=os.getenv("deepseek"))


client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

def read_tasks(filepath):
    with open(filepath,'r') as f:
        return f.read()

def summarize_tasks(tasks):
    prompt = f''' Give a brief view for the below topic and mention its advantages and disadvantages:
    the topic is {tasks}'''

    

    response = client.chat.completions.create(model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": prompt},
    ],
    stream=False
        
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    tasks = read_tasks('tasks.txt')
    summary = summarize_tasks(tasks)
    print("Summary of Tasks:")
    print(summary)