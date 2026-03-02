# 🛡️ AI Cyber Responder

An AI-powered cybersecurity incident response chatbot that provides **instant, structured action plans** for security incidents. Built with a Flask backend powered by **Groq (Llama 3)** and a custom HTML/CSS/JS frontend.

---

## 🚀 Features

- 🤖 **AI-Powered Responses** — Uses Groq's Llama 3.3 70B model for fast, expert-level cybersecurity guidance
- 🔐 **Incident Response Plans** — Generates immediate containment, investigation, and remediation steps
- 💬 **Real-time Chat UI** — Smooth, animated chatbot interface with dark/light mode
- ⚡ **Fast & Free** — Groq API offers 14,400 free requests/day with no credit card required
- 🎨 **Cybersecurity-themed UI** — Full-page hero, animated cursor, video background

---

## 📁 Project Structure

```
ai-cyber-chatbot/
├── Backend/
│   ├── app.py           # Flask API server
│   ├── requirement.txt  # Python dependencies
│   └── .env             # API keys (never commit this)
└── Frontend/
    ├── ui.html          # Main frontend page
    ├── uj.js            # JavaScript logic
    └── ux.css           # Styles
```

---

## 🛠️ Setup & Installation

### 1. Clone / Open the project

```bash
cd ai-cyber-chatbot/Backend
```

### 2. Install Python dependencies

```bash
pip install -r requirement.txt
```

### 3. Configure environment variables

Create a `.env` file inside the `Backend/` folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get a **free** Groq API key at 👉 [console.groq.com](https://console.groq.com)

### 4. Start the backend server

```bash
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
```

### 5. Open the frontend

Open `Frontend/ui.html` directly in your browser — that's it!

---

## 💡 Example Questions to Ask

- `We detected multiple failed login attempts from unknown IPs followed by a successful admin login.`
- `Our server is sending unusual outbound traffic at 3AM. What should we do?`
- `An employee clicked a phishing link and their credentials may be compromised.`
- `We found ransomware encrypted files on our network drive.`
- `What is a SQL injection attack and how do I prevent it?`

---

## 🔧 Tech Stack

| Layer       | Technology                |
| ----------- | ------------------------- |
| Frontend    | HTML, CSS, JavaScript     |
| Backend     | Python, Flask, Flask-CORS |
| AI Model    | Groq API — Llama 3.3 70B  |
| Environment | python-dotenv             |

---

## ⚠️ Security Notes

- **Never commit `.env`** to GitHub — add it to `.gitignore`
- The backend runs in debug mode by default — disable for production (`debug=False`)
- CORS is open for development — restrict origins in production

---

## 📄 License

MIT License — free to use and modify.
