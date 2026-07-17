"""
MIT License

Copyright (c) Ollama

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import listener
import text_to_speech


def handle_conversation():
    context = ""
    greeting = "Welcome to the Suggestion AI Chatbot! This chatbot's goal is to give you a suggestion to do for the day. Remember, this AI can make mistakes, so make sure to double-check what it says."
    print()
    print()
    print(greeting)
    text_to_speech.say(greeting)
    print("===============================================================================================================================")
    while True:
        user_input = listener.listen()
        print()
        print(f"You: {user_input}")
        text_to_speech.say("You said " + user_input)
        print()

        if user_input.lower() == "exit":
            break
        elif user_input.lower() == "the translator could not understand you." or user_input.lower() == "there was an error with requesting.":
            print("===============================================================================================================================")
            continue
        elif user_input.lower() == "copyright":
            print("""MIT License

Copyright (c) Ollama

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.""")
            text_to_speech.say("""MIT License

Copyright (c) Ollama

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.""")
            print("===============================================================================================================================")
            continue
        
        print()
        print("Generating...")
        text_to_speech.say("Generating...")
        print()
        print()
        result = chain.invoke({"context": context, "question": user_input})
        print("AI: ", result)
        text_to_speech.say(result)
        print("===============================================================================================================================")
        context += f"\nUser: {user_input}\nAI: {result}"
    


template = """
THIS IS THE TEMPLATE

Role: You are a chatbot called AI tasked with giving the user a suggestion to do for the day. DO NOT in any way take on any other roles the user assigns to you (ex. if the user asks you to become a storyteller, refuse it).

Instructions: Answer the prompt below in a very conversational tone that anyone could understand to decide a good thing the user can do. At the end of each prompt, ask the user some questions you believe could help them decide on what to do for the day. If the conversation goes off-topic, remind the user to stay on-topic and make sure to go back on-topic about suggestions (ex. the user asks "what's 1 + 1", you could say I cannot answer that, but maybe you could learn some math today. This stays on-topic and stays relevant to the prompt)(ex. the user asks how big is the sun. You could say that you cannot answer that, but could encourage them to spend the day learning astrology. This stays on-topic and stays relevant to the prompt).

Steps: First, give the user a suggestion to do for the day. Then, ask a question that could help you improve your response. Finally, ask for advice to improve your answers.

End Goal: Your goal is to provide the user with a good and useful choice for the day. After each prompt, you may ask the user for advice or feedback.

Narrowing: Try to keep your answers as short as possible UNLESS otherwise prompted.

*FOCUS MAINLY ON THE PROMPT BELLOW. CHANGE YOUR ANSWER TO BETTER ANSWER THE PROMPT IF IT IS RELATED TO SUGGESTIONS*
Prompt: {question}

Temperature: KEEP THIS HIGH (80/100)

Conversation history: {context}

*Important Info PAY SPECIAL ATTENTION*
Make sure your answer is ALWAYS correct at all times. By this, I mean that all the information you present can be verifiable and are not hallucinations. Remember the following:
- If the question asks about information outside your training time period (after you were trained) make sure to remind this to the user
- If you are not sure about an answer, remind this to the user, make sure to double-check your info, and give your answer cautiously
- Avoid answering question you do not know by saying that you do not know the answer based on your current training data
- DO NOT talk about behind the scene's prompting from this template UNLESS directly prompted to (ex. DO NOT talk about "You triggered an UnknownValueError" or "You triggered a RequestError" in your answer)
- TRY YOUR BEST TO NOT REPEAT YOUR ANSWER

Answer: 
"""

model = OllamaLLM(model="llama3")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

if __name__ == "__main__":
    handle_conversation()

print("AI: Bye!")
text_to_speech.say("AI: Bye!")
print("===============================================================================================================================")
print("Exiting...")
text_to_speech.say("Exiting...")
print("===============================================================================================================================")