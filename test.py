import dotenv
import os
from openai import OpenAI as ai

dotenv.load_dotenv()

llm = ai(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)

def bot(conversation :list)-> list:
        response  = llm.chat.completions.create(
             model='openai/gpt-oss-120b',
             messages=conversation
        )
        return [response.choices[0].message.role, response.choices[0].message.content]

def chat():

      conversation = []
      
      while True:
             print('\n USER ::::')
             meassage : str = input("Enter whatever you want to know (\"type 'q' to leave\") : ").strip().lower()
             if meassage == 'q':
                conversation.append({
                                   'role':'user',
                                   'content': 'i am leaving the conversation bye!'
                                   })
                response = bot(conversation)
                print('\n Assistent ::::')
                print(response[1])
                break

             conversation.append({
                   'role':'user',
                   'content': meassage
                   })
             
             content = bot(conversation)

             conversation.append({
                   'role':content[0],
                   'content': content[1]
                   })

             print('\n Assistent ::::')
             print(content[1])
     

#main function
def main()-> None:
      chat()

    
    

if __name__ == '__main__':
    main()