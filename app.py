from flask import Flask, render_template, request
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

from gemini_ai_helper import get_ai_response

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    response = None
    if request.method == 'POST':
        user_prompt = request.form.get('prompt')
        if user_prompt:
            try:
                response = get_ai_response(user_prompt)
            except Exception as e:
                response = f"Error: {str(e)}"
    return render_template('index.html', result=response)

if __name__ == "__main__":
    app.run(debug=True)
