"""
Flask web application for Indian States Chatbot
"""

from flask import Flask, render_template, request, jsonify
from indian_states_chatbot_complete import IndianStatesChatbot

app = Flask(__name__)
chatbot = IndianStatesChatbot(mode="factual")


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    
    response = chatbot.get_response(user_message)
    
    return jsonify({
        'response': response,
        'mode': chatbot.mode
    })


@app.route('/switch_mode', methods=['POST'])
def switch_mode():
    data = request.json
    new_mode = data.get('mode', 'factual')
    
    message = chatbot.switch_mode(new_mode)
    
    return jsonify({
        'message': message,
        'current_mode': chatbot.mode
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
