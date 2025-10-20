Quick run instructions

1. Copy `.env.example` to `.env` and set your GEMINI_API_KEY (or GOOGLE_API_KEY):

   GEMINI_API_KEY=AIzaSyDkpYIdAcrYB-AhZh-zt3kCSFXU12wHf48
   GEMINI_MODEL=gemini-1.5-flash

2. Install dependencies if you haven't already:

   pip install -r requirements.txt

3. Run the app with your local Python:

   C:\Users\skmds\AppData\Local\Programs\Python\Python313\python.exe app.py

4. Open http://127.0.0.1:5000 in your browser.

Notes:
- Keep your API keys secret. Do not commit `.env` to source control.
- If the API key is expired or invalid, the app will automatically fall back to a simple local response.
