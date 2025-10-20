from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv
from language_handler import LanguageHandler

# Load environment variables
load_dotenv()

# Configure Google Gemini API
# Support either GEMINI_API_KEY or GOOGLE_API_KEY from .env/environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not GEMINI_API_KEY:
    # Log a clear message; the server can still start for non-AI flows
    print("[WARN] GEMINI_API_KEY/GOOGLE_API_KEY not set. AI responses will use a basic fallback until configured in .env")
else:
    genai.configure(api_key=GEMINI_API_KEY)

# Use a current model name; adjust if you have access to a different tier
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
model = genai.GenerativeModel(MODEL_NAME)

app = Flask(__name__,
            template_folder='templates',
            static_folder='static',
            static_url_path='/static')
CORS(app)  # Enable CORS for all routes
lang_handler = LanguageHandler()
conversation_history = {}  # Use a dict to track conversations per user


def generate_basic_response(user_text: str) -> str:
    """Heuristic fallback when Gemini isn't configured.
    Keeps tone supportive and under ~150 words.
    """
    text = user_text.lower()
    if any(g in text for g in ["hi", "hello", "hey"]):
        return (
            "Hi, I'm here to listen and help. How are you feeling today? "
            "I'm here to provide support and resources for your mental health."
        )
    if any(w in text for w in ["stress", "anxious", "anxiety", "depress", "sad", "overwhelm"]):
        return (
            "I'm sorry you're going through this. You're not alone, and it's okay to ask for help. "
            "A few quick steps that may help: slow, deep breaths, a short walk, and writing down what feels hardest. "
            "Remember, professional help is available if you need it."
        )
    if "appoint" in text or "counsel" in text:
        return (
            "While I can't schedule appointments, I encourage you to reach out to your campus counseling center "
            "or a mental health professional for personalized support."
        )
    return (
        "Thanks for sharing. I'm here with you. Can you tell me a bit more about what's been most challenging lately? "
        "Remember, you're not alone and support is available."
    )

@app.route('/health')
def health_check():
    return jsonify({'status': 'ok'})

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    print("Received chat request")
    try:
        if not request.is_json:
            print("Request is not JSON")
            return jsonify({'error': 'Request must be JSON'}), 400
            
        print("Request data:", request.json)
        user_message = request.json.get('message', '')
        if not user_message:
            print("No message provided")
            return jsonify({'error': 'Message is required'}), 400
            
        user_id = request.json.get('user_id', 'default')
        print(f"Processing message: '{user_message}' from user: {user_id}")
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500
    
    # Initialize conversation history for new users
    if user_id not in conversation_history:
        conversation_history[user_id] = []
    
    # Process language
    try:
        lang_info = lang_handler.process_message(user_message)
        detected_lang = lang_info['detected_language']
        english_message = lang_info['english_translation']
        print(f"Detected language: {detected_lang}")
        print(f"English translation: {english_message}")
    except Exception as e:
        print(f"Language processing error: {str(e)}")
        return jsonify({'error': 'Could not process language. Please try again.'}), 500
    
    # Check for emergency keywords in English translation and other languages
    emergency_keywords = [
        # English
        'suicide', 'kill myself', 'want to die', 'end my life',
        # Telugu
        'ఆత్మహత్య', 'చనిపోవాలనుకుంటున్నాను', 'చావాలనుకుంటున్నాను', 'బ్రతకాలనిపించడంలేదు', 
        'నేను చనిపోతాను', 'నేను చనిపోతాన్ను', 'నేను సచ్చిపోతున్నాను', 'ప్రాణం తీసుకుంటా', 
        'నాకు బ్రతకాలనిపించడంలేదు', 'నేను చావాలనుకుంటున్నాను', 'సచ్చిపోతా', 'చచ్చిపోతా', 
        'చావాలని ఉంది', 'చావాలి', 'బతకలేను', 'బతకాలనిపించడంలేదు'
    ]
    is_emergency = any(keyword in english_message.lower() for keyword in emergency_keywords)
    
    if is_emergency:
        emergency_response = lang_handler.get_default_response('emergency', detected_lang)
        return jsonify({'response': emergency_response, 'is_emergency': True})
    
    # Add message to conversation history
    conversation_history[user_id].append(english_message)
    
    # Format conversation history for context
    context = "\n".join([f"{'User' if i%2==0 else 'Assistant'}: {msg}" 
                        for i, msg in enumerate(conversation_history[user_id][-6:])])
    
    # Get response from Gemini or fallback.
    # If the Gemini/Google API is not configured or returns an error (expired key, quota, etc.)
    # fall back to a simple built-in response so the UI remains usable.
    try:
        prompt = f"""You are a compassionate AI assistant helping students with mental health concerns.
Remember to:
1. Be supportive and non-judgmental
2. Suggest professional help when appropriate
3. Maintain confidentiality
4. Share relevant resources
5. Help schedule appointments when requested

Previous conversation:
{context}

User's message: {english_message}

Important: Always respond in a helpful and empathetic way. Keep responses under 150 words."""

        print(f"Sending prompt to Gemini: {prompt}")
        # If no API key configured, use the local heuristic fallback
        if not GEMINI_API_KEY:
            print("No GEMINI_API_KEY configured — using local fallback response.")
            assistant_english = generate_basic_response(english_message)
        else:
            try:
                response_obj = model.generate_content(prompt)
            except Exception as e:
                # Log the API error and gracefully fall back
                print(f"Gemini API error (falling back to local response): {str(e)}")
                import traceback
                print("Full traceback:")
                print(traceback.format_exc())
                assistant_english = generate_basic_response(english_message)
            else:
                if not response_obj:
                    print("Gemini API returned empty response — using fallback")
                    assistant_english = generate_basic_response(english_message)
                else:
                    assistant_text = (response_obj.text or '').strip()
                    # Don't print response here - may contain Unicode that crashes Windows console
                    if not assistant_text:
                        print("Empty response text from Gemini — using fallback")
                        assistant_english = generate_basic_response(english_message)
                    else:
                        assistant_english = assistant_text
    except Exception as e:
        # Catch unexpected errors in preparing/sending the prompt and fallback
        print(f"Unexpected error while generating response: {str(e)}")
        import traceback
        print("Full traceback:")
        print(traceback.format_exc())
        assistant_english = generate_basic_response(english_message)
    conversation_history[user_id].append(assistant_english)
    
    # Translate response back to user's language if not English
    final_text = assistant_english
    if detected_lang != 'en':
        final_text = lang_handler.translate_from_english(assistant_english, detected_lang)
    
    return jsonify({
        'response': final_text,
        'language_info': lang_info,
        'is_emergency': False
    })

if __name__ == '__main__':
    app.run(debug=True)
