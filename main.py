import chat_bot as cb

#main function
def main()-> None:

      chat_bot = cb.ChatBot()
      
      chat_bot.chat()
      print(f'\n***Consumed Tokens : {chat_bot.total_tokens} ***')

if __name__ == '__main__':
    main()
