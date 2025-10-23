from flask import Flask, render_template, jsonify, request
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

OPENAI_API_KEY=os.environ.get('OPENAI_API_KEY')

if OPENAI_API_KEY:
    os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
    chatModel = ChatOpenAI(model="gpt-3.5-turbo")
    
    # Simple prompt without context variable
    simple_prompt = (
        "You are a helpful medical assistant. "
        "Answer medical questions to the best of your ability. "
        "If you don't know the answer, say that you don't know. "
        "Use three sentences maximum and keep the answer concise. "
        "Always remind users to consult with healthcare professionals for medical advice."
    )
    
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", simple_prompt),
            ("human", "{input}"),
        ]
    )
    chain = prompt | chatModel
else:
    # Fallback if no API key
    chain = None

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    print(f"User input: {msg}")
    
    if not OPENAI_API_KEY:
        return "Please set your OPENAI_API_KEY in the .env file to use the chatbot."
    
    if not chain:
        return "Chat model not initialized. Please check your API key."
    
    try:
        response = chain.invoke({"input": msg})
        print(f"Response: {response.content}")
        return str(response.content)
    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {str(e)}"

if __name__ == '__main__':
    print("Starting Medical Chatbot Server...")
    print("Server will be available at: http://localhost:8080")
    print("Note: You need to set your OPENAI_API_KEY in the .env file")
    app.run(host="0.0.0.0", port=8080, debug=True)
