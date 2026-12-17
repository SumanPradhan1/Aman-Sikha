# text="generative Ai is amazing"
# words=text.split()
# print(words)
# print("total words:",len(words))

# import streamlit as st # type: ignore
# st.title("my first ai application")
# st.write("welcome to generative all!")
# name=st.text_input("enter your name")
# if st.button("submit"):
#     st.success(f"hello{name}!,how are you")

# import streamlit as st
# st.title("my Ai chatbot")
# question=st.chat_input("ask something...")
# if question:
#     st.chat_message("use").write(question)
#     st.chat_message("assistant").write("you asked:"+question)

# from openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
# client=OpenAI()
# responce=client.responces.create(model="gpt-6.2-sol",input="explain generative all in simple words")
# print(responce.output_text)

import streamlit as st
import random
st.title ("AI Rost Generator")
st.subheader("Ready to get rosted?")
name=st.text_input("enter your name")
roasts=["Aman-overacting king sikha-drama queen.",
        "Aman can't survive without sikha!",
        "Aman's oxygen supply is sikha...",
        "aman's life runs on sikha battery!"
        ]
if st.button("Roast me"):
    if name:
        st.error(f"{name} goudaaa🍌")
        st.write(random.choice(roasts))
    else:
        st.error("please enter your name!")
