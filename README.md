
# VyapaarMitra AI

### Your Business. Your Language. Your AI.

**AI for Every Business**

VyapaarMitra AI is a multilingual, voice-first AI assistant designed to guide Indian Micro, Small and Medium Enterprises (MSMEs) through the Udyam Registration process.

## 1. Problem Statement

Many small business owners face difficulties understanding government registration procedures because of language barriers, complex instructions and limited digital knowledge.

## 2. Our Solution

VyapaarMitra AI provides a simple conversational assistant that helps business owners understand the Udyam Registration journey.

### Key Features

- Multilingual support: English, Tamil and Hindi.
- Voice input using speech recognition.
- Spoken AI responses.
- AI-powered guidance using Google Gemini.
- Step-by-step Udyam Registration assistance.
- Conversation context to avoid repeatedly asking questions.
- Privacy-focused responses that discourage sharing sensitive information.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML |
| Styling | CSS |
| Interactivity | JavaScript |
| Backend | Python Flask |
| AI Model | Google Gemini |
| Voice Input | Web Speech API |
| Voice Output | Speech Synthesis API |

## 4. How It Works

1. The user opens VyapaarMitra AI.
2. The user selects English, Tamil or Hindi.
3. The user types or speaks a question.
4. Flask receives the message.
5. Gemini AI generates a relevant response.
6. The assistant displays and speaks the response.
7. The user follows the guidance and completes actual registration through the official Udyam portal.

## 5. Project Architecture

User
  |
  v
Web Interface (HTML, CSS, JavaScript)
  |
  v
Flask Backend (Python)
  |
  v
Google Gemini AI
  |
  v
Multilingual AI Response
  |
  v
Text and Voice Output

Official Udyam Registration is completed separately on the government portal.

## 6. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/ash19200678-bit/vyapaarmitra-ai.git
cd vyapaarmitra-ai
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 3: Activate the environment

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file:

```bash
nano .env
```

Add your own Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Save the file. Never upload your `.env` file or API key to GitHub.

### Step 6: Run the application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## 7. Privacy and Security

- The assistant does not ask users to share Aadhaar numbers, PAN numbers, GSTIN, OTPs, passwords or bank details in chat.
- Sensitive verification must be completed directly through the official government portal.
- The application does not submit government registration applications.
- The `.env` file is excluded from Git using `.gitignore`.

## 8. Official Udyam Registration Portal

https://udyamregistration.gov.in/

Udyam Registration is free and paperless. Users should complete the actual registration only through the official government website.

## 9. Project Status

Current prototype includes:

- Working Flask application.
- Gemini AI integration.
- English, Tamil and Hindi support.
- Voice input and spoken responses.
- Udyam registration guidance.
- Privacy-focused conversation instructions.
- Public GitHub repository.

## 10. Future Enhancements

- Additional Indian language support.
- Improved speech recognition.
- Mobile-friendly experience.
- More MSME guidance features.
- Improved accessibility.

## 11. GitHub Repository

https://github.com/ash19200678-bit/vyapaarmitra-ai

---

**Developed for EY Techathon 7.0**

### VyapaarMitra AI

**Your Business. Your Language. Your AI.**
