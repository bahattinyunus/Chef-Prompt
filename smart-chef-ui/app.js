document.addEventListener('DOMContentLoaded', () => {
    const sendBtn = document.getElementById('send-btn');
    const promptInput = document.getElementById('prompt-input');
    const chatHistory = document.getElementById('chat-history');
    const chips = document.querySelectorAll('.chip');
    const themeToggle = document.querySelector('.theme-toggle');

    // Theme toggle functionality
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('light-theme');
        if (document.body.classList.contains('light-theme')) {
            document.documentElement.style.setProperty('--bg-primary', '#f8fafc');
            document.documentElement.style.setProperty('--bg-secondary', '#ffffff');
            document.documentElement.style.setProperty('--text-primary', '#0f172a');
            document.documentElement.style.setProperty('--text-secondary', '#64748b');
            document.documentElement.style.setProperty('--border', '#e2e8f0');
            themeToggle.textContent = '☀️ Mod';
        } else {
            // Reset to dark theme
            document.documentElement.style.setProperty('--bg-primary', '#0f172a');
            document.documentElement.style.setProperty('--bg-secondary', '#1e293b');
            document.documentElement.style.setProperty('--text-primary', '#f8fafc');
            document.documentElement.style.setProperty('--text-secondary', '#94a3b8');
            document.documentElement.style.setProperty('--border', '#334155');
            themeToggle.textContent = '🌙 Mod';
        }
    });

    // Auto-resize textarea
    promptInput.addEventListener('input', function() {
        this.style.height = '50px';
        this.style.height = (this.scrollHeight) + 'px';
    });

    // Handle send button click
    sendBtn.addEventListener('click', () => {
        const message = promptInput.value.trim();
        if (message) {
            addMessage(message, 'user');
            promptInput.value = '';
            promptInput.style.height = '50px';
            
            // Simulate AI response
            setTimeout(() => {
                simulateAIResponse(message);
            }, 1000);
        }
    });

    // Handle enter key in textarea
    promptInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendBtn.click();
        }
    });

    // Handle quick chips
    chips.forEach(chip => {
        chip.addEventListener('click', () => {
            promptInput.value = `I need help with ${chip.textContent.toLowerCase()}. Can you give me some ideas?`;
            promptInput.focus();
        });
    });

    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = text;
        
        messageDiv.appendChild(contentDiv);
        chatHistory.appendChild(messageDiv);
        
        // Scroll to bottom
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    function simulateAIResponse(userMessage) {
        const responses = [
            "That sounds like an intriguing concept! For a molecular approach, consider using agar-agar or sodium alginate to create unique textures.",
            "To optimize the cost of that recipe, you might swap the primary protein for a seasonal alternative without compromising the flavor profile.",
            "I've analyzed the flavor compounds. Pairing that ingredient with something rich in umami, like miso or aged cheese, will elevate the dish significantly."
        ];
        
        const randomResponse = responses[Math.floor(Math.random() * responses.length)];
        addMessage(randomResponse, 'bot');
    }
});
