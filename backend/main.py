from fastapi import FastAPI, Form, Depends, Response
from sqlalchemy.orm import Session
from twilio.twiml.messaging_response import MessagingResponse
from fastapi.middleware.cors import CORSMiddleware
import models, database

# Create the database tables if they don't exist
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Allow the frontend (React) to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

conversation_state = {}

@app.post("/whatsapp")
async def whatsapp_reply(From: str = Form(...), Body: str = Form(...), db: Session = Depends(get_db)):
    sender_id = From
    message_body = Body.strip()
    
    # Initialize response object for Twilio
    resp = MessagingResponse()
    
    # If user says "reset", clear their state (good for testing)
    if message_body.lower() == "reset":
        if sender_id in conversation_state:
            del conversation_state[sender_id]
        resp.message("Conversation reset. Say Hi to start over.")
        return Response(content=str(resp), media_type="application/xml")

    # Initialize state if new user
    if sender_id not in conversation_state:
        conversation_state[sender_id] = {"step": 0, "product": "", "name": ""}

    user_state = conversation_state[sender_id]
    step = user_state["step"]
    
    # LOGIC FLOW
    
    # Step 0: User sends "Hi" (or anything to start) -> Server asks for Product
    if step == 0:
        resp.message("Which product is this review for?")
        user_state["step"] = 1
    
    # Step 1: User sends Product -> Server asks for Name
    elif step == 1:
        user_state["product"] = message_body
        resp.message("What's your name?")
        user_state["step"] = 2

    # Step 2: User sends Name -> Server asks for Review
    elif step == 2:
        user_state["name"] = message_body
        product = user_state["product"]
        resp.message(f"Please send your review for {product}.")
        user_state["step"] = 3

    # Step 3: User sends Review -> Server saves to DB -> Reset
    elif step == 3:
        review_text = message_body
        
        # Save to Database
        new_review = models.Review(
            contact_number=sender_id,
            user_name=user_state["name"],
            product_name=user_state["product"],
            product_review=review_text
        )
        db.add(new_review)
        db.commit()
        db.refresh(new_review)

        resp.message(f"Thanks {user_state['name']} -- your review for {user_state['product']} has been recorded.")
        
        # Clear user state so they can review another product later
        del conversation_state[sender_id]

    # Return XML response to Twilio
    return Response(content=str(resp), media_type="application/xml")

@app.get("/api/reviews")
def get_reviews(db: Session = Depends(get_db)):
    # Fetch all reviews from the database
    reviews = db.query(models.Review).all()
    return reviews

@app.get("/")
def home():
    return {"message": "WhatsApp Review Backend is Running!"}