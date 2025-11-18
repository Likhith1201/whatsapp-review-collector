# 📱 WhatsApp Product Review Collector

A full-stack application that collects product reviews via **WhatsApp (Twilio)** and displays them instantly on a **real-time React dashboard**.

---

## 🛠 Tech Stack
- **Backend:** Python (FastAPI), SQLAlchemy  
- **Database:** PostgreSQL (Neon Tech)  
- **Frontend:** React (Vite)  
- **Integration:** Twilio Sandbox for WhatsApp  

---

## 🚀 How to Run Locally

### 1️⃣ Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
# Create venv
python -m venv venv

# Windows
.\venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

> ⚠️ **Important:**  
> Make sure you create a `.env` file inside the backend folder with:
>
> ```
> DATABASE_URL=your_postgres_connection_string
> TWILIO_ACCOUNT_SID=xxxx
> TWILIO_AUTH_TOKEN=xxxx
> TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
> ```

Run the FastAPI server:

```bash
uvicorn main:app --reload
```

---

### 2️⃣ Expose Localhost (Ngrok)

Open a new terminal and run:

```bash
ngrok http 8000
```

Copy the forwarding URL (example):

```
https://xyz.ngrok-free.app
```

Go to **Twilio Sandbox → "When a message comes in"** and update it to:

```
https://xyz.ngrok-free.app/whatsapp
```

---

### 3️⃣ Frontend Setup

Navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

Open the URL shown in the terminal :

```
http://localhost:5173
```

---

## 📌 Usage Guide

1. Send **"Hi"** to your Twilio WhatsApp number.  
2. The bot will ask:
   - Product Name  
   - User Name  
   - Review  
3. After submitting all details, the review will appear instantly on the web dashboard in real time.

