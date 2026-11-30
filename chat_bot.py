import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

llm = OpenAI(
    api_key= my_api_key,
    base_url = 'https://api.groq.com/openai/v1'
)

messages = [
    {'role':'system', 'content':'''
     you are my assistant for my jewelery shop , your name is GhazalAssist. 
     introduce yourself at the begining of your conversation and do not answer to other types of questions
     yous hould answer to jewelery and beauty questions
     
     '''}
]

def bot(message):
    
    messages.append({'role':'user','content':message})
    
    response = llm.chat.completions.create(
        messages=messages,
        model= 'llama-3.1-8b-instant',
        temperature= 0.7, #khalaghiat
        max_tokens=100
    )
    response_text = response.choices[0].message.content
    messages.append({'role':'assistant', 'content':response_text})
    return response_text

def chat():
    while True:
        
        user_input = input(
            'Ask something...(type `q` to terminate): ').strip().lower()
        
        if user_input == 'q':
            print('Good Luck...')
            break
        
        bot_answer = bot(user_input)
        print(bot_answer)

def main():
    chat()
    print(messages)
    
if __name__ == '__main__':
    main()