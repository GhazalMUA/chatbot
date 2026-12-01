'''
128000 token = context window 128000
tedade token hai ke dar ane vahed on llm mitone pardazesh kone shamele input+ output ke khodesh tolid mikone 
baraye har llm moteghayer va unique hastesh
harcheghadr conversation ma toolanitar beshe in messages list toolanitar mishe pas dar nahayat in rsponse + history+ query nabayad bishtar az 128000 token beshe va 
in ye hard limit hastesh context_length model masalan 128000 hast 
hala gharare in history ro modirit konim. 
harbar darim hazineye bishtari miparzdazim
rahe hal hai ke darim:
                1-masaln hamishe 5ta payame akharo save kon
                in khobe vali bayad havasemon be masaln avalin message ke mishod role:system, bashe
                rahe hal inhe ke ye array dahet bashim vaseye system messages va baraye message haye user va response haye llm ye arraey jodagoone dahste bashim
                intori oon message haye system miss nemishan.
                va mitoonim limit masaln 5ta message akharo tooye arraye messsage negahdarim va az avale list shoro kone be hazfe payam, injori hamishe 5taye akhario
                ma sav darim va ehtemale ine be +128000 limitation bokhorim kheili kam mishe
                
                
                2-rahe hal mesle Gooya:
                                ye history behemon mide az kole chat. intori ye summery darim ye 
'''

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
        
        
        # the messages as the llm's history should begin with some instgructions and then the conversations can be appended to the list.
        self.messages = [
            {'role':'system', 'content':'''
            you are my assistant for my jewelery shop , your name is GhazalAssist. 
            introduce yourself at the begining of your conversation and do not answer to other types of questions
            yous hould answer to jewelery and beauty questions. 
            '''
            }
        ]
        
        
    def trim_messages(self,max_num=4):
        
        if len(self.messages) < 4:
            return
        
        # just saving syste role based messages.
        system_messages = [msg for msg in self.messages if msg['role'] == 'system']
        
        #anything without system role:
        other_messages = [msg for msg in self.messages if msg['role'] != 'system']
        
        #ham mitoni inja dade limit ro moshakhas koni ham az max_number estefde konim
        trimed_messages = other_messages[-max_num:] 
        
        # liste nahaeiye messages ma
        self.messages = [*system_messages, *trimed_messages]
            
        
    
    def bot(self,message):
        
        self.messages.append({'role':'user','content':message})
        
        response = llm.chat.completions.create(
            messages=self.messages,
            model= 'llama-3.1-8b-instant',
            temperature= 0.7, #creativity
            max_tokens=100,
            stream = True )
        
        
        # 4 lines below are commentred because I set the stream parametere inside the response to True
        # every world that llm generates, we can see , we dont wait until the full answer 
        # of llm will be ready. but be carefull that the rersponse will be iterable that we
        # will chunck it and then receive it
        # for saving the response of the llm into 'messages' , we also should enable changing because 
        # after complitation of a response we can save it to the conversation history.

        
        # response_text = response.choices[0].message.content
        
        # self.total_tokens = self.total_tokens + response.usage.total_tokens
        # self.input_tokens = self.input_tokens + response.usage.prompt_tokens
        # self.output_tokens = self.output_tokens + response.usage.completion_tokens
        
        response_text = ''
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                
                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta
                
            if chunk.usage:       # in chunck.usage masrafe token ro dar akharin delta (word) behemin mide.
                                   # age behemon in parametre usage ro bede, chunck.usage nabayad khali bashe age por bashe mishe True va mishe 
                                   # 3ta parameter ro azash estekhraj kardesh
                
                self.total_tokens = self.total_tokens + chunk.usage.total_tokens
                self.input_tokens = self.input_tokens + chunk.usage.prompt_tokens
                self.output_tokens = self.output_tokens + chunk.usage.completion_tokens
                
        print()
         
        # here I add the assistant(llm responses) to the messages list for keeping history
        self.messages.append({'role':'assistant', 'content':'response_text'})
        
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
            
            self.bot(user_input) 
            
            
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