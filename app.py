"""
Flask App - Medical Symptom Chatbot
"""
import os
import uuid
import sys
from flask import Flask, render_template, request, jsonify, session

sys.path.insert(0, os.path.dirname(__file__))

app = Flask(__name__)
app.secret_key = 'medbot-secret-key-2024'

# Initialize chatbot
conversation_manager = None
symptoms_list = None

def init_chatbot():
    global conversation_manager, symptoms_list
    try:
        import joblib
        symptoms_list = joblib.load('models/symptoms_list.pkl')
        from chatbot.conversation_manager import ConversationManager
        conversation_manager = ConversationManager(symptoms_list)
        print("✓ Chatbot initialized successfully!")
        return True
    except FileNotFoundError:
        print("⚠ Model not found. Training now...")
        try:
            from train_model import train
            train()
            import joblib
            symptoms_list = joblib.load('models/symptoms_list.pkl')
            from chatbot.conversation_manager import ConversationManager
            conversation_manager = ConversationManager(symptoms_list)
            print("✓ Model trained and chatbot ready!")
            return True
        except Exception as e:
            print(f"✗ Error: {e}")
            return False

@app.route('/')
def index():
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return render_template('index.html')

@app.route('/api/start', methods=['POST'])
def start_chat():
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    
    sid = session['session_id']
    
    if not conversation_manager:
        return jsonify({'error': 'Chatbot not initialized'}), 500
    
    conversation_manager.new_session(sid)
    greeting = conversation_manager.sessions[sid]
    
    return jsonify({
        'message': "👋 Hello! I'm **MedBot**, your AI medical assistant.\n\nPlease describe your symptoms in simple words, and I'll ask a few follow-up questions to help identify possible conditions.\n\n*Example: \"I have fever and headache\" or \"I'm feeling very tired and have a cough\"*\n\n⚠️ **Disclaimer:** This is not a medical diagnosis. Always consult a qualified doctor.",
        'type': 'greeting',
        'session_id': sid
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    if not conversation_manager:
        return jsonify({'error': 'Chatbot not initialized. Please restart the server.'}), 500
    
    data = request.get_json()
    message = data.get('message', '').strip()
    
    if not message:
        return jsonify({'error': 'Empty message'}), 400
    
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    
    sid = session['session_id']
    
    try:
        response = conversation_manager.process_message(sid, message)
        return jsonify(response)
    except Exception as e:
        return jsonify({
            'message': f'An error occurred: {str(e)}. Please type "restart" to begin again.',
            'type': 'error',
            'symptoms': []
        })

@app.route('/api/reset', methods=['POST'])
def reset():
    if 'session_id' in session:
        sid = session['session_id']
        if conversation_manager:
            conversation_manager.reset_session(sid)
    return jsonify({'status': 'reset', 'message': 'Session reset successfully'})

@app.route('/api/symptoms', methods=['GET'])
def get_symptoms():
    if symptoms_list:
        return jsonify({'symptoms': symptoms_list})
    return jsonify({'symptoms': []})

if __name__ == '__main__':
    print("🏥 Starting MedBot - Medical Symptom Chatbot...")
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    if init_chatbot():
        print("🚀 Server running at http://localhost:5001")
        app.run(debug=True, port=5001, host='0.0.0.0')
    else:
        print("❌ Failed to initialize chatbot. Check requirements.")
