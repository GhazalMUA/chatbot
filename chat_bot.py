import os
from dotenv import load_dotenv
from openai import OpenAI
import tiktoken

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

llm = OpenAI(
    api_key= my_api_key,
    base_url = 'https://api.groq.com/openai/v1'
)

class ChatBot:
    def __init__(self):
        
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
        
        self.messages = [
            {'role':'system', 'content':'''
            you are my assistant for my jewelery shop , your name is GhazalAssist. 
            introduce yourself at the begining of your conversation and do not answer to other types of questions
            yous hould answer to jewelery and beauty questions. 
            '''
            }
        ]
    
    def bot(self,message):
        
        self.messages.append({'role':'user','content':message})
        
        response = llm.chat.completions.create(
            messages=self.messages,
            model= 'llama-3.1-8b-instant',
            temperature= 0.7, #creativity
            max_tokens=100
        )
        response_text = response.choices[0].message.content
        self.messages.append({'role':'assistant', 'content':response_text})
        
        self.total_tokens = self.total_tokens + response.usage.total_tokens
        self.input_tokens = self.input_tokens + response.usage.prompt_tokens
        self.output_tokens = self.output_tokens + response.usage.completion_tokens
        
        return response_text

    def chat(self):
        
        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            
            user_input = input(
                'Ask something...(type `q` to terminate): ').strip().lower()
            
            if user_input == 'q':
                print('Good Luck...')
                break
            
            token_count = len(encoding.encode(user_input))
            if token_count > 10:
                print('your prompt exceeded the limit, please try a shorter one ...')
                continue
            
            if self.total_tokens > 300:
                print('you exceeded the limit, I will see you tomorrow...')
                break
            
            bot_answer = self.bot(user_input)
            print(bot_answer)
            
    def report(self):
        for message in self.messages:
            print(message)        
        print(f'consumed_tokens: {self.total_tokens}')    
        
        # Guess every 1m input costs 5 cent
        # Guess evey 1m output costs 8 cent
        print(f'$: {(self.input_tokens*0.005 + self.output_tokens*0.008) / 1000000}')
        
            

def main():
    cb = ChatBot()
    cb.chat()
    cb.report()
     
if __name__ == '__main__':
    main()