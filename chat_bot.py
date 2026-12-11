import dotenv
import os
from openai import OpenAI as ai

dotenv.load_dotenv()

class ChatBot:
      def __init__(self):
            self.llm = ai(
                  api_key=os.getenv('GROQ_API_KEY'),
                  base_url='https://api.groq.com/openai/v1'
                  )

            self.input_token_cost = 0.02
            self.output_token_cost = 0.05
            
            self.input_tokens = 0
            self.output_tokens = 0
            self.total_tokens = 0

            #System Rules
            self.conversation = [{
                 'role': 'system',
                 'content' : '''your name is "Rose" first explain little bit about'''
                   }]


      def bot(self, conversation :list)-> list:
            response  = self.llm.chat.completions.create(
                model='openai/gpt-oss-120b',
                messages=conversation
                )

            # Tokens getting
            self.input_tokens += response.usage.prompt_tokens
            self.output_tokens += response.usage.completion_tokens 
            self.total_tokens += response.usage.total_tokens

            return [response.choices[0].message.role, response.choices[0].message.content]

      def chat(self):
           while True:
            print('\n USER ::::')
            meassage : str = input("Enter whatever you want to know (\"type 'q' to leave\") : ").strip().lower()
            if meassage == 'q':
                self.conversation.append({
                                'role':'user',
                                'content': 'i am leaving the conversation bye!'
                                })
                response = self.bot(self.conversation)
                print('\n Assistent ::::')
                print(response[1])
                break

            self.conversation.append({
                'role':'user',
                'content': meassage
                })
            
            content = self.bot(self.conversation)

            self.conversation.append({
                'role':content[0],
                'content': content[1]
                })

            print('\n Assistent ::::')
            print(content[1])
      
      def report(self):

           print('\n\t\t************ REPORT **************')
           for message in self.conversation:
               if(message.get('role') == 'system'):
                    continue
               print(message)
           print(f'\n***Consumed Tokens : {self.total_tokens} ***')
           print('\n\t\t************ COST **************')
           print('\t\ttoken \t Cost')
           print('Input Token : \t', self.input_tokens, '\t', self.input_tokens*self.input_token_cost)
           print('Output Token : \t', self.output_tokens, '\t', self.output_tokens*self.output_token_cost)
           print('Total :\t\t\t', (self.input_tokens*self.input_token_cost) + (self.output_tokens*self.output_token_cost) )
           
           