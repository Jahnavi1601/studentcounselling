# Mental Health Support Chat

AI-powered mental health support chat application with multi-language support.

## Features
- 🤖 AI-powered chat using Google Gemini 2.5 Flash
- 🌍 Multi-language support (English, Hindi, Telugu, Tamil, etc.)
- 🚨 Emergency keyword detection
- 💬 Conversation history
- 📱 Responsive design

## Live Demo
Deployed on Railway: [Your URL will be here after deployment]

## Tech Stack
- Backend: Flask (Python)
- AI: Google Gemini API
- Frontend: HTML, CSS, JavaScript
- Deployment: Railway

## Local Development

1. Clone the repository
```bash
git clone https://github.com/Jahnavi1601/studentcounselling.git
cd studentcounselling
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Create `.env` file with your API key
```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

4. Run the application
```bash
python app.py
```

5. Open http://127.0.0.1:5000

## Deployment

Deployed on Railway with automatic deployments from the main branch.

## Environment Variables

Required environment variables:
- `GEMINI_API_KEY` - Your Google Gemini API key
- `GEMINI_MODEL` - Model name (default: gemini-2.5-flash)

## License

MIT License
