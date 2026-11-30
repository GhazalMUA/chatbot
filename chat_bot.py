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
        
        model= 'llama-3.1-8b-instant'
    )
    return response.choices[0].message.content


def main():
    user_input = input('Ask something...')
    bot_answer = bot(user_input)
    print(bot_answer)



if __name__ == '__main__':
    main()