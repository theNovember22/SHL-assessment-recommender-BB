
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
        const assistantMessage = chatResponse.reply || 'Sorry, something went wrong. Please try again.';

        // Add assistant message to UI and history
        addMessage(assistantMessage, 'assistant');
        messageHistory.push({ role: 'assistant', content: assistantMessage });

        if (Array.isArray(chatResponse.recommendations) && chatResponse.recommendations.length > 0) {
            addRecommendations(chatResponse.recommendations);
        }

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

function addRecommendations(recommendations) {
    const wrapper = document.createElement('div');
    wrapper.classList.add('message', 'assistant');

    const title = document.createElement('div');
    title.textContent = 'Recommended assessments:';
    wrapper.appendChild(title);

    const list = document.createElement('ul');

    recommendations.forEach((item) => {
        const listItem = document.createElement('li');
        const link = document.createElement('a');
        link.href = item.url;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.textContent = item.name;
        listItem.appendChild(link);

        const details = [];
        if (item.test_type) details.push(item.test_type);
        if (item.duration) details.push(item.duration);
        if (item.remote_testing) details.push(`Remote: ${item.remote_testing}`);
        if (item.adaptive_irt) details.push(`Adaptive: ${item.adaptive_irt}`);

        if (details.length > 0) {
            const meta = document.createElement('div');
            meta.textContent = details.join(' | ');
            listItem.appendChild(meta);
        }

        list.appendChild(listItem);
    });

    wrapper.appendChild(list);
    messagesDiv.appendChild(wrapper);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}
