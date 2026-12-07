The LangChain Research Tool is a Streamlit-based application that uses Google's Gemini AI model to explain research papers in different styles and lengths.

Users can select a research paper, choose an explanation style, and specify how detailed the explanation should be. The application generates an explanation using LangChain and Gemini.
Technologies Used

Python

LangChain

Google Gemini AI

Streamlit

Python-dotenv

How It Works

1. User Input

The user selects three options:

paper_input: Selected research paper.

style_input: Preferred explanation style.

length_input: Desired explanation length.

2. Gemini Model Initialization

The ChatGoogleGenerativeAI class connects the application to Google's Gemini model.

3. Prompt Template

The application loads template.json using LangChain's load_prompt() function.

The JSON template contains placeholders for the three user inputs.

4. Creating the Chain

The following LCEL expression connects the prompt template and the Gemini model:

chain = template | model

The pipe operator passes the formatted prompt to the model.

5. Generating the Response

When the user clicks Submit, chain.invoke() sends the selected inputs through the chain and gets the AI response.

6. Displaying the Output

st.markdown(response.content) displays the generated explanation in the Streamlit application.