from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Google Gemini API
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please set it in .env file.")

genai.configure(api_key=GOOGLE_API_KEY)

# Function to get available models
def get_available_model():
    """Get first available generative model"""
    try:
        models = genai.list_models()
        for model in models:
            # Check if model supports generateContent
            if 'generateContent' in model.supported_generation_methods:
                print(f"Using model: {model.name}")
                return model.name
    except Exception as e:
        print(f"Error listing models: {e}")
    
    # Fallback models
    fallback_models = [
        'gemini-2.0-flash',
        'gemini-1.5-pro',
        'gemini-1.5-flash',
        'gemini-pro',
    ]
    return fallback_models[0]

# Get the model to use
MODEL_NAME = get_available_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Call Google Gemini API
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(user_message)
        
        bot_response = response.text
        
        return jsonify({'response': bot_response}), 200
    
    except ValueError as e:
        return jsonify({'error': f'Configuration error: {str(e)}'}), 500
    except Exception as e:
        error_msg = str(e)
        return jsonify({'error': f'Error: {error_msg}'}), 500

def get_bot_response(user_message):
    """Generate a response using Google Gemini API"""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(user_message)
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
