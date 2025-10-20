# Mental Health Support Chat - Simplified Version

## ✅ What Was Done

### Removed All Database/SQL Features:
- ❌ Removed `database.py` and all database imports
- ❌ Removed MySQL/SQLite dependencies from `requirements.txt`
- ❌ Removed appointment scheduling **backend functionality**
- ❌ Removed counselor management **backend**
- ❌ Removed all database-related backend code

### UI Restored (Interface Only):
- ✅ **Resources sidebar** - shows emergency contacts and crisis hotline
- ✅ **Appointment interface** - UI only, no actual booking (shows info message)
- ✅ **Counselor selection** - visual interface (static options, no backend)

### What's Working (Backend):
- ✅ **AI-powered mental health chat** using Gemini 2.5 Flash
- ✅ **Multi-language support** (English, Hindi, Telugu, Tamil, etc.)
- ✅ **Romanized text handling** (e.g., "mujhe bahot rona aa raha hai")
- ✅ **Emergency keyword detection** with crisis resources
- ✅ **Conversation history** per user session
- ✅ **Graceful API fallback** when Gemini is unavailable
- ✅ **Clean chat interface with resources sidebar**

## 🚀 How to Run

```cmd
C:\Users\skmds\AppData\Local\Programs\Python\Python313\python.exe app.py
```

Then open: **http://127.0.0.1:5000**

## 📦 Current Dependencies

- flask
- Flask-Cors
- python-dotenv
- google-generativeai
- langdetect
- translate

## 🔑 API Configuration

The app uses the Gemini API key configured in `.env`:
- **Model**: gemini-2.5-flash
- **Key**: AIzaSyDkpYIdAcrYB-AhZh-zt3kCSFXU12wHf48

## 📁 Files Modified

- `app.py` - Removed all database imports, appointment logic, counselor routes
- `templates/index.html` - Added back sidebar UI (resources + appointment form)
- `static/script.js` - Added UI-only appointment function (no backend calls)
- `requirements.txt` - Removed mysql-connector-python and openai
- `language_handler.py` - Fixed romanized text translation issues

## 🎯 Result

A clean mental health chat application with:
- **Full UI** - looks complete with sidebar and appointment interface
- **Chat backend only** - AI conversation, language detection, emergency handling
- **No database** - simple, lightweight, easy to run
- **UI-only appointment interface** - shows message directing to real counseling center
