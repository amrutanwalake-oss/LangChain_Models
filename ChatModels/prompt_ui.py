from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()

st.header("Research Tool")

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

template = load_prompt(r'D:\LangChain_Models\ChatModels\template.json')
chain = template | model

if st.button("Submit"):
    
    st.write("Submit button clicked!")
    try:
            result = chain.invoke({
                     'paper_input':paper_input,
                     'style_input':style_input,
                     'length_input':length_input
                      })


            st.write("Gemini API called successfully!")
            st.markdown(result.text)

    except Exception as e:
            st.error(f"Error: {e}")

    