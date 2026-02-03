# AI Chatbot Using LLMs

Project Objective
Design and implement a full-stack AI chatbot application using modern AI tools and software engineering practices.

 Tech Stack
- *Backend:* FastAPI  
- *Frontend:* Streamlit  
- *Programming Language:* Python  
- *AI:* Large Language Model API (OpenAI)  
- *Version Control* : GitHub  

Project Structure

project-folder
backend
main.py
 frontend
app.py
requirements.txt
 README.md

Features
- Chatbot interface to send messages and receive responses from AI
- FastAPI backend serving API requests
- Streamlit frontend for user-friendly interaction
- Secure handling of API keys via environment variables
- Full-stack project structure for modularity

Setup Instructions

Step 1: Clone the Repository

git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

Step 2: Install Dependencies

pip install -r requirements.txt

Step 3: Set Environment Variable for API Key (Windows Example)

setx OPENAI_API_KEY "your_real_key_here"

Step 4: Run Backend

cd backend
uvicorn main:app --reload

Step 5: Run Frontend

cd frontend
streamlit run app.py

Step 6: Open Browser

The Streamlit frontend should open automatically. Chat with your AI chatbot.

Notes

API keys are never stored in code; environment variables are used for security.
Compatible with Windows, MacOS, and Linux.
Backend and frontend are modular and can be extended further.

Author
Name: Kavya
GitHub: https://github.com/kav08-hub