let currentMode = 'factual';

const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const factualBtn = document.getElementById('factual-btn');
const conversationalBtn = document.getElementById('conversational-btn');

// Send message on button click
sendBtn.addEventListener('click', sendMessage);

// Send message on Enter key
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Mode switching
factualBtn.addEventListener('click', () => switchMode('factual'));
conversationalBtn.addEventListener('click', () => switchMode('conversational'));

function sendMessage() {
    const message = userInput.value.trim();
    
    if (!message) return;
    
    // Display user message
    addMessage(message, 'user');
    userInput.value = '';
    
    // Send to backend
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        addMessage(data.response, 'bot');
    })
    .catch(error => {
        console.error('Error:', error);
        addMessage('Sorry, something went wrong. Please try again.', 'bot');
    });
}

function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = sender === 'user' ? 'user-message' : 'bot-message';
    
    // Convert markdown-style bold to HTML
    const formattedText = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    messageDiv.innerHTML = `<p>${formattedText.replace(/\n/g, '<br>')}</p>`;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function switchMode(mode) {
    fetch('/switch_mode', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ mode: mode })
    })
    .then(response => response.json())
    .then(data => {
        currentMode = data.current_mode;
        
        // Update button states
        if (currentMode === 'factual') {
            factualBtn.classList.add('active');
            conversationalBtn.classList.remove('active');
        } else {
            conversationalBtn.classList.add('active');
            factualBtn.classList.remove('active');
        }
        
        addMessage(`Mode switched to ${currentMode}`, 'bot');
    })
    .catch(error => {
        console.error('Error:', error);
    });
}
