function sendMessage() {
    const userInput = document.getElementById('user-input');
    const message = userInput.value.trim();
    
    if (message === '') return;
    
    // Add user message to chat
    addMessage(message, 'user');
    userInput.value = '';

    // Send message to server
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        },
        body: JSON.stringify({ 
            message: message,
            user_id: 'default'  // Add a default user ID
        })
    })
    .then(async response => {
        let data;
        try { data = await response.json(); } catch (e) { data = { error: 'Invalid server response' }; }
        if (!response.ok || data.error) {
            addMessage(data.error || 'Sorry, there was an error processing your message.', 'bot');
            return;
        }
        addMessage(data.response, 'bot');
    })
    .catch(error => {
        console.error('Error:', error);
        addMessage('Sorry, there was an error processing your message.', 'bot');
    });
}

// UI-only function for appointment interface
function showAppointmentInfo() {
    const counselor = document.getElementById('counselor-select').value;
    const date = document.getElementById('appointment-date').value;
    
    if (!counselor || !date) {
        addMessage('Please select both a counselor and date to check availability.', 'bot');
        return;
    }
    
    addMessage(`To schedule an appointment with ${counselor} on ${date}, please contact your university counseling center directly. This is a demo interface - appointment booking is not available in this version.`, 'bot');
}

function addMessage(message, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);
    messageDiv.textContent = message;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Allow sending message with Enter key
document.getElementById('user-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});