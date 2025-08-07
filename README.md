# AI-Powered Mental Health Chatbot

A comprehensive mental health support chatbot built with React/TypeScript frontend and FastAPI backend, featuring AI-powered conversations, user authentication, and conversation history tracking.

## 🚀 Features

- **AI-Powered Conversations**: Intelligent responses using advanced language models
- **User Authentication**: Secure login and registration system
- **Conversation History**: Track and review past conversations
- **Real-time Chat Interface**: Modern, responsive chat UI
- **Mental Health Support**: Specialized responses for mental health topics
- **Database Storage**: Persistent storage of user data and conversations

## 🛠️ Tech Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development and building
- **Tailwind CSS** for styling
- **Axios** for API communication

### Backend
- **FastAPI** (Python) for the API server
- **SQLAlchemy** for database ORM
- **SQLite** for data storage
- **JWT** for authentication
- **Pydantic** for data validation

## 📁 Project Structure

```
ChatbotProject/
├── chatbot-frontend/          # React/TypeScript frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── App.tsx           # Main app component
│   │   └── main.tsx          # Entry point
│   ├── package.json          # Frontend dependencies
│   └── vite.config.ts        # Vite configuration
├── backend/                   # FastAPI backend
│   ├── app/
│   │   ├── auth.py           # Authentication logic
│   │   ├── database.py       # Database configuration
│   │   ├── main.py           # FastAPI application
│   │   ├── models.py         # Database models
│   │   └── schemas.py        # Pydantic schemas
│   ├── requirements.txt      # Python dependencies
│   └── chatbot.db           # SQLite database
└── README.md                 # This file
```

## 🚀 Getting Started

### Prerequisites

- **Node.js** (v16 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/SiriChow/AI-POWERED-MENTAL-HEALTH-CHATBOT.git
   cd AI-POWERED-MENTAL-HEALTH-CHATBOT
   ```

2. **Set up the Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Set up the Frontend**
   ```bash
   cd ../chatbot-frontend
   npm install
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```
   The API will be available at `http://localhost:8000`

2. **Start the Frontend Development Server**
   ```bash
   cd chatbot-frontend
   npm run dev
   ```
   The frontend will be available at `http://localhost:5173`

3. **Access the Application**
   Open your browser and navigate to `http://localhost:5173`

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./chatbot.db
```

### Model Files

**Note**: The AI model files (`bert_model_onnx.zip` and `dialogpt_model_onnx.zip`) are not included in this repository due to size limitations. You'll need to:

1. Download the required model files
2. Place them in the `backend/` directory
3. Update the model loading paths in the code if necessary

## 📖 API Documentation

Once the backend is running, you can access the interactive API documentation at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Key Endpoints

- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /chat/` - Send message to chatbot
- `GET /conversations/` - Get user's conversation history

## 🎯 Usage

1. **Register/Login**: Create an account or log in to your existing account
2. **Start Chatting**: Begin a conversation with the AI chatbot
3. **View History**: Access your previous conversations from the dashboard
4. **Get Support**: The chatbot is designed to provide mental health support and guidance

## 🔒 Security Features

- JWT-based authentication
- Password hashing
- Input validation and sanitization
- CORS protection

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Important Disclaimer

This chatbot is designed for educational and support purposes only. It is not a substitute for professional mental health care. If you're experiencing a mental health crisis, please contact a mental health professional or emergency services immediately.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/SiriChow/AI-POWERED-MENTAL-HEALTH-CHATBOT/issues) page
2. Create a new issue with detailed information about your problem
3. Include your operating system, Python/Node.js versions, and error messages

## 🙏 Acknowledgments

- Built with modern web technologies for optimal user experience
- Designed with mental health awareness and support in mind
- Open source and community-driven development

---

**Made with ❤️ for mental health support and education** 