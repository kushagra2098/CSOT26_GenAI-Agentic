import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

class ChatAgent:
     

    def __init__(self,model,max_turns):
        self.model = model
        self.max_turns=max_turns
        self.messages = [
            {
                "role": "system",
                "content": "You are Jarvis, an AI assistant serving Kushagra."
            }
        ]

    def call_model(self):

        response = client.chat.completions.create(
            model=self.model,
            messages=self.messages
        )

        return response.choices[0].message.content 

    def trim_history(self):

        while len(self.messages) > (2 * self.max_turns + 1):
            del self.messages[1:3]  



def run_chatbot():
    """
    A terminal chatbot that holds a coherent multi-turn conversation.

    Your implementation should:
    - Start with a system message that sets the assistant's behaviour.
    - Maintain a `messages` list with alternating user/assistant turns.
    - Append the assistant's reply to `messages` after each call.
    - Resend the full history on every API call.
    - Allow the user to type 'exit' or 'quit' to end the session.

    Stretch:
    - Add a '/reset' command that clears history so you can feel context loss live.
    - Add a '/tokens' command that prints response.usage after the last call.
    """
    print("Chose the model")
    print('1.NVIDIA ')
    print('2.OpenAI ')
    print('3.Google: Gemma ')
    print('4.GoTo')

    choice = input("Enter choice: ")

    if choice == "1":
        model = "nvidia/nemotron-3-super-120b-a12b:free"
    elif choice == "2":
        model = "openai/gpt-oss-120b:free"
    elif choice == '3':
        model =  "google/gemma-4-31b-it:free"   
    else:
        model = "openrouter/free"


    N=int(input("No. of max responses you want to saved at a time")) 
    agent = ChatAgent(model,N)
    
    
    
    

    print("Chat started. Type 'exit' to quit.\n")

    while True:
        # TODO: take user input
         
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye Master!")
            break


        # TODO: append the user turn to messages

        agent.messages.append(
            {
            "role": "user",
            "content": user_input}
            
        )
        agent.trim_history()
        
        # TODO: call the API with the full messages list

        reply = agent.call_model()


        # TODO: append the assistant turn to messages

        agent.messages.append(

            {
            "role": "assistant","content": reply
            }
        )
        # TODO: print the reply

        print("Jarvis:", reply)
        

if __name__ == "__main__":
    run_chatbot()