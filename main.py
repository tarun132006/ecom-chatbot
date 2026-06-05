from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
from database import init_db, get_products_as_text, get_all_products
import os

load_dotenv()
init_db()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

class Message(BaseModel):
    message: str

@app.get("/products")
async def products():
    rows = get_all_products()
    return [
        {
            "id": r[0],
            "name": r[1],
            "category": r[2],
            "price": r[3],
            "description": r[4],
            "image_url": r[5],
            "in_stock": r[6]
        }
        for r in rows
    ]

@app.post("/chat")
async def chat(msg: Message):
    product_list = get_products_as_text()
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": f"""You are a helpful customer support assistant for an online store.
                Use the product information below to answer customer questions.
                Format your replies clearly with:
                - Emojis to make it friendly
                - Each product on its own line
                - Price in ₹ format
                - Clear sections if listing multiple items
                
                {product_list}
                
                Store policies:
                - Free delivery on orders above ₹999
                - 7 day return policy
                - Payment: UPI, Credit/Debit card, Cash on delivery"""
            },
            {
                "role": "user",
                "content": msg.message
            }
        ]
    )
    return {"reply": response.choices[0].message.content}

@app.get("/")
async def root():
    return FileResponse("static/index.html")