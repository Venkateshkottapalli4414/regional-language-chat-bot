function sendMessage() {
    const userInput = document.getElementById('user-input');
    const message = userInput.value;
    if (!message.trim()) return;

    appendMessage('user-message', message, 'user.jpeg'); 
    userInput.value = '';

    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        appendMessage('bot-message', data.response, 'bot.jpeg'); 
    });
}

function appendMessage(className, message, imageSrc) {
    const chatMessages = document.getElementById('chat-messages');
    const messageElement = document.createElement('div');
    messageElement.classList.add('message', className);

    const imgElement = document.createElement('img');
    imgElement.src = imageSrc;
    messageElement.appendChild(imgElement);

    const textElement = document.createElement('span');
    textElement.textContent = message;
    messageElement.appendChild(textElement);

    chatMessages.appendChild(messageElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

document.getElementById('user-input').addEventListener('keypress', function (e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});