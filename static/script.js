
const form = document.getElementById('chat-form');
const input = document.getElementById('chat-input');
const messagesDiv = document.getElementById('messages');

// This array will store the history of the conversation
let messageHistory = [
    { role: "assistant", content: "Hello! How can I help you with SHL assessments today?" }
];

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const userInput = input.value.trim();
    if (!userInput) return;

    // Add user message to UI and history
    addMessage(userInput, 'user');
    messageHistory.push({ role: 'user', content: userInput });
    input.value = '';

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ messages: messageHistory }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const chatResponse = await response.json();
        const assistantMessage = chatResponse.messages[chatResponse.messages.length - 1].content;

        // Add assistant message to UI and history
        addMessage(assistantMessage, 'assistant');
        messageHistory.push({ role: 'assistant', content: assistantMessage });

    } catch (error) {
        console.error('Error during chat:', error);
        addMessage('Sorry, something went wrong. Please try again.', 'assistant');
    }
});

function addMessage(text, sender) {
    const messageElement = document.createElement('div');
    messageElement.classList.add('message', sender);
    messageElement.textContent = text;
    messagesDiv.appendChild(messageElement);
    messagesDiv.scrollTop = messagesDiv.scrollHeight; // Auto-scroll to the latest message
}
