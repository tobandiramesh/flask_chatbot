# Flask Google Gemini Chatbot

A simple Flask-based chatbot that integrates with Google's Gemini AI API.

## Features

- 🤖 Real-time chat with Google Gemini AI
- 💬 Clean and intuitive UI
- ⚡ Fast AI responses
- 🎨 Modern gradient design
- 📱 Responsive layout
- ✨ Powered by Google's latest Generative AI

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key (free tier available)

## Getting Your Google Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click **"Create API Key"**
3. Choose **"Create API key in new project"** or select existing project
4. Copy the API key
5. Keep it safe - don't share it!

**Free Tier:** Google offers free API calls for Gemini (with rate limits)

## Installation

### 1. Navigate to the project directory
```bash
cd flask_chatbot
```

### 2. Create a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API key
Create a `.env` file in the project root:
```
GOOGLE_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Google Gemini API key.

## Usage

### Run the application
```bash
python app.py
```

### Access the chatbot
Open your browser and navigate to:
```
http://localhost:5000
```

Start chatting! The AI will respond using Google's Gemini model.

## Project Structure

```
flask_chatbot/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (API key)
├── .gitignore         # Git ignore file
├── templates/
│   └── index.html     # Chat UI
└── README.md          # This file
```

## Configuration

### Changing the Model
You can use different Gemini models in `app.py`:
```python
model = genai.GenerativeModel('gemini-pro')  # Current model
# model = genai.GenerativeModel('gemini-1.5-pro')  # If available
```

### Adjusting Response Settings
In `app.py`, you can modify generation parameters:
```python
response = model.generate_content(
    user_message,
    generation_config=genai.types.GenerationConfig(
        temperature=0.7,
        max_output_tokens=500,
    )
)
```

## Troubleshooting

### "GOOGLE_API_KEY not found" error
- Verify your API key is in the `.env` file
- Make sure the `.env` file is in the project root
- Restart the Flask app after updating `.env`

### "Invalid API key" error
- Check your API key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- Generate a new key if needed

### Port already in use
- Change the port in `app.py`:
```python
app.run(debug=True, port=5001)  # Use 5001 instead of 5000
```

### Rate limiting
- Free tier has usage limits
- Check your quotas at [Google AI Studio](https://makersuite.google.com/app/apikey)

## Security Notes

- **Never commit `.env` file** - it's in `.gitignore` for safety
- Keep your API key private
- Don't share your `.env` file with others
- Regenerate the key if you think it's been compromised

## Upgrading Later

Want to try other AI providers?
- **OpenAI ChatGPT** - Replace with `openai` library
- **HuggingFace** - Use `transformers` library
- **Anthropic Claude** - Use `anthropic` library

## License

This project is open source and available under the MIT License.
