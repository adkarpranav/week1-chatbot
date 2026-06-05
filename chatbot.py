import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

data=[]
def call_model(prompt):
    response = client.chat.completions.create(
        model="deepseek/deepseek-v4-flash",
        messages=data,
    )
    return response.choices[0].message.content
    pass


def run_chatbot():

    firstmsg="Chat started. Type 'exit' to quit."
    print(firstmsg)
    count=1
    while True:
        if count>15:
            del data[0]
            print("data history overflow, everything before the last 15 prompts is cleared")
        userinput=input()
        if userinput=="exit" or userinput=="quit":
            print('Goodbye!')
            break
        
        data.append({'role':'user','content':userinput})
        data.append({'role':'assistant','content':call_model(userinput)})
        print(call_model(userinput))
        count+=1
        print()
        pass

if __name__ == "__main__":
    run_chatbot()
