from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoModelForCausalLM, AutoTokenizer, AutoModelForSequenceClassification
import torch
import os

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load DialoGPT model and tokenizer
try:
    # Load DialoGPT
    dialogpt_model_name = "microsoft/DialoGPT-medium"
    dialogpt_tokenizer = AutoTokenizer.from_pretrained(dialogpt_model_name)
    dialogpt_tokenizer.padding_side = 'left'
    dialogpt_model = AutoModelForCausalLM.from_pretrained(dialogpt_model_name)
    
    # Load BERT for sentiment analysis
    bert_model_name = "nlptown/bert-base-multilingual-uncased-sentiment"
    bert_tokenizer = AutoTokenizer.from_pretrained(bert_model_name)
    bert_model = AutoModelForSequenceClassification.from_pretrained(bert_model_name)
    
    print("Both DialoGPT and BERT models loaded successfully!")
except Exception as e:
    print(f"Error loading models: {e}")
    raise

class ChatMessage(BaseModel):
    message: str

# Store conversation history
conversation_history = {}

def analyze_sentiment(text: str) -> int:
    """Analyze sentiment using BERT model"""
    try:
        inputs = bert_tokenizer(text, return_tensors="pt", truncation=True, padding=True)
        outputs = bert_model(**inputs)
        predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
        sentiment_score = torch.argmax(predictions).item()
        return sentiment_score
    except Exception as e:
        print(f"Error in sentiment analysis: {e}")
        return 3  # Neutral sentiment as fallback

def get_response(message: str, session_id: str = "default") -> str:
    try:
        # Initialize conversation history if not exists
        if session_id not in conversation_history:
            conversation_history[session_id] = []
        
        # Add user message to history
        conversation_history[session_id].append(message)
        
        # Analyze sentiment
        sentiment_score = analyze_sentiment(message)
        
        # Combine conversation history (last 3 messages for context)
        recent_history = conversation_history[session_id][-3:]
        chat_history = " ".join(recent_history)
        
        # Encode the input
        input_ids = dialogpt_tokenizer.encode(chat_history + dialogpt_tokenizer.eos_token, return_tensors='pt')
        
        # Generate response with improved parameters
        output = dialogpt_model.generate(
            input_ids,
            max_length=200,
            pad_token_id=dialogpt_tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            do_sample=True,
            top_k=50,
            top_p=0.9,
            temperature=0.7,
            repetition_penalty=1.2
        )
        
        # Decode and clean up response
        response = dialogpt_tokenizer.decode(output[:, input_ids.shape[-1]:][0], skip_special_tokens=True)
        
        # Add response to history
        conversation_history[session_id].append(response)
        
        # Handle specific mental health related keywords and situations
        message_lower = message.lower()
        
        # Job loss related responses
        if any(phrase in message_lower for phrase in ['lost my job', 'fired', 'laid off', 'unemployed']):
            return "I'm really sorry to hear about your job loss. This can be a very challenging time. Remember that this is a temporary situation, and many people have gone through similar experiences. Would you like to talk about how you're coping with this change?"
        
        # Sadness and depression related responses
        elif any(word in message_lower for word in ['sad', 'depressed', 'unhappy', 'down']):
            return "I'm sorry to hear you're feeling down. It's completely normal to feel this way, especially during difficult times. Would you like to talk about what's making you feel this way? I'm here to listen."
        
        # Anxiety and stress related responses
        elif any(word in message_lower for word in ['anxious', 'worried', 'stressed']):
            return "I understand that anxiety can be really challenging. Would you like to share what's causing you to feel this way? Sometimes talking about our worries can help us feel better."
        
        # Positive emotions
        elif any(word in message_lower for word in ['happy', 'good', 'great']):
            return "I'm glad to hear you're feeling positive! What's bringing you this happiness? It's wonderful to hear about good moments."
        
        # Greeting responses
        elif any(word in message_lower for word in ['hi', 'hello', 'hey']):
            return "Hello! I'm here to listen and support you. How are you feeling today?"
        
        # How are you responses
        elif 'how are you' in message_lower or 'how u doin' in message_lower:
            return "I'm here to support you. How are you feeling today? I'm ready to listen if you want to talk about anything."
        
        # Adjust response based on sentiment
        if sentiment_score <= 2:  # Negative sentiment
            return "I notice you might be feeling down. I'm here to listen and support you. Would you like to talk more about what's on your mind?"
        elif sentiment_score >= 4:  # Positive sentiment
            return response + " I'm glad to hear you're in a positive mood!"
        else:  # Neutral sentiment
            return response
            
    except Exception as e:
        print(f"Error generating response: {e}")
        return "I'm here to listen and support you. Could you tell me more about how you're feeling?"

@app.post("/chat")
async def chat_endpoint(message: ChatMessage):
    try:
        response = get_response(message.message)
        return {"response": response}
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Mental Health Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 