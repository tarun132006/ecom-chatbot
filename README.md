# 🛍️ ShopAI — AI-Powered E-commerce Chatbot

> A full-stack e-commerce store with an intelligent AI customer support chatbot, built with FastAPI and powered by LLaMA 3.3 via Groq.

🔗 **Live Demo:** [ecom-chatbot-production.up.railway.app](https://ecom-chatbot-production.up.railway.app)

---

## ✨ Features

- 🤖 **AI Chatbot** — Powered by LLaMA 3.3 (70B), answers product queries, prices, stock status, and store policies in real time
- 🛒 **Full E-commerce Store** — Product catalog with category filters, add to cart, and cart sidebar
- 📦 **Product Database** — SQLite database with 8 products across multiple categories
- 💬 **Smart Replies** — Chatbot understands natural language and responds with formatted, friendly replies
- 📱 **Fully Responsive** — Works on mobile, tablet, and desktop
- ⚡ **Fast & Lightweight** — Built with FastAPI, deployed on Railway with auto-deploy from GitHub

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI | LLaMA 3.3 70B via Groq API |
| Database | SQLite |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Deployment | Railway |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```
ecom-chatbot/
├── main.py              # FastAPI backend + API endpoints
├── database.py          # SQLite database setup + queries
├── requirements.txt     # Python dependencies
├── Procfile             # Deployment configuration
├── railway.toml         # Railway deployment settings
├── .env.example         # Environment variables template
└── static/
    └── index.html       # Full frontend (HTML + CSS + JS)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Groq API key (free at [console.groq.com](https://console.groq.com))

### Installation

```bash
# Clone the repository
git clone https://github.com/tarun132006/ecom-chatbot.git
cd ecom-chatbot

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Add your GROQ_API_KEY to .env file

# Run the app
uvicorn main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the frontend |
| GET | `/products` | Returns all products as JSON |
| POST | `/chat` | Sends message to AI, returns reply |

### Example Chat Request
```json
POST /chat
{
  "message": "Do you have any headphones?"
}
```

### Example Response
```json
{
  "reply": "Yes! 🎧 We have the Sony WH-1000XM5 for ₹29,999 — premium noise cancelling headphones. Currently In Stock! Would you like to know more?"
}
```

---

## 🧠 How the AI Works

```
User sends DM
     ↓
FastAPI receives message at /chat
     ↓
Product catalog fetched from SQLite
     ↓
Groq API called with system prompt + product data + user message
     ↓
LLaMA 3.3 generates intelligent, formatted reply
     ↓
Response sent back to frontend
```

---

## 🌍 Deployment

This app is deployed on **Railway** with automatic deployments from GitHub.

Every `git push` to `main` triggers a new deployment automatically.

To deploy your own instance:
1. Fork this repository
2. Create a Railway account at [railway.app](https://railway.app)
3. Connect your GitHub repo
4. Add `GROQ_API_KEY` as an environment variable
5. Generate a domain under Settings → Networking

---

## 📸 Screenshots

> Home page with product catalog and AI chatbot widget

![ShopAI Screenshot](https://ecom-chatbot-production.up.railway.app)

---

## 🔮 Future Improvements

- [ ] Admin panel to manage products without code
- [ ] User authentication and order history
- [ ] Checkout and payment integration (Razorpay)
- [ ] Conversation memory for multi-turn chat
- [ ] Product search and sorting
- [ ] Email notifications for orders

---

## 👨‍💻 Author

**Katakam Tarun Karthik Reddy**

- GitHub: [@tarun132006](https://github.com/tarun132006)
- LinkedIn: [tarun-karthik-reddy](https://linkedin.com/in/tarun-karthik-reddy)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).