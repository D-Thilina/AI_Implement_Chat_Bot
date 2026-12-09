import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


llm = OpenAI(
    api_key = os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)

def bot(conversation):
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages=conversation
    )
    return [response.choices[0].message.role ,response.choices[0].message.content]
    

def chat():
    while True:

        conversation = []

        user_input = input('Ask something ( if You want to leave -> press \'q\'):')

        conversation.append({
            'role': 'user',
            'content' : user_input

        })

        if(user_input == 'q'):
            
            print(bot([{
                'role': 'user',
                'content': 'I am leave now, Buy!'
            }])[1])
            break

        bot_answer = bot(conversation)

        conversation.append({
                    'role': bot_answer[0],
                    'content' : bot_answer[1]
        })
        
        print(bot_answer[1])


#main function
def main():
    chat()
    

if __name__ == '__main__':
    main()