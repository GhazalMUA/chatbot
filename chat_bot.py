import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
my_api_key = os.getenv("GROQ_API")

llm = OpenAI(
    api_key= my_api_key,
    base_url = 'https://api.groq.com/openai/v1'
)

def bot(message):
    response = llm.chat.completions.create(
        messages= [
                    {'role':'user', message:message}
                    ],
        
        model= 'llama-3.1-8b-instant',
        temperature= 0.7, #khalaghiat
        max_tokens=100
    )
    return response.choices[0].message.content

def main():
    while True:
        
        user_input = input('Ask something...(type `q` to terminate)').strip().lower()
        if user_input == 'q':
            print('Good Luck...')
            break
        
        bot_answer = bot(user_input)
        print(bot_answer)


if __name__ == '__main__':
    main()