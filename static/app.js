const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendButton = document.getElementById('send-button');

let sessionId = null;

function appendMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);

    const bubbleDiv = document.createElement('div');
    bubbleDiv.classList.add('bubble');

    // Simple logic to convert basic markdown (like bold) or line breaks
    // For a more advanced parsing, we could use marked.js, but this works for basic needs.
    const formattedText = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');

    bubbleDiv.innerHTML = formattedText;

    messageDiv.appendChild(bubbleDiv);
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showTypingIndicator() {
    const indicatorDiv = document.createElement('div');
    indicatorDiv.classList.add('message', 'system');
    indicatorDiv.id = 'typing-indicator';

    const bubbleDiv = document.createElement('div');
    bubbleDiv.classList.add('bubble', 'loading');
    bubbleDiv.innerHTML = '<span></span><span></span><span></span>';

    indicatorDiv.appendChild(bubbleDiv);
    chatMessages.appendChild(indicatorDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function hideTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) {
        indicator.remove();
    }
}

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    appendMessage(text, 'user');
    userInput.value = '';

    showTypingIndicator();

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: text,
                session_id: sessionId
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        hideTypingIndicator();

        const reader = response.body.getReader();
        const decoder = new TextDecoder('utf-8');
        let done = false;

        while (!done) {
            const { value, done: readerDone } = await reader.read();
            done = readerDone;
            if (value) {
                const chunk = decoder.decode(value, {stream: true});
                const lines = chunk.split('\n\n');
                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        const dataStr = line.replace('data: ', '');
                        if (dataStr.trim() !== '') {
                            const data = JSON.parse(dataStr);
                            if (data.error) {
                                appendMessage(`Error: ${data.error}`, 'system');
                            } else {
                                sessionId = data.session_id;
                                // Indicate which agent is speaking
                                let prefix = '';
                                if (data.node === 'supervisor') prefix = '👔 ';
                                else if (data.node === 'research') prefix = '🔍 ';
                                else if (data.node === 'itinerary') prefix = '🗓️ ';
                                appendMessage(prefix + data.response, 'system');
                            }
                        }
                    }
                }
            }
        }

    } catch (error) {
        hideTypingIndicator();
        appendMessage('Sorry, an error occurred while connecting to the agent. Please try again.', 'system');
        console.error('Error:', error);
    }
}

sendButton.addEventListener('click', sendMessage);

userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});
