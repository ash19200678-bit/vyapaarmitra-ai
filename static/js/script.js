
const SpeechRecognition =
    window.SpeechRecognition || window.webkitSpeechRecognition;

let recognition = null;
let conversationHistory = [];

function addMessage(message, type) {
    const chatBox = document.getElementById("chatBox");
    const div = document.createElement("div");

    div.className = type === "user"
        ? "user-message"
        : "bot-message";

    div.textContent = message;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;

    return div;
}

function getLanguage() {
    return document.getElementById("language").value;
}

function startListening() {
    if (!SpeechRecognition) {
        document.getElementById("voiceStatus").textContent =
            "Speech recognition is not supported in this browser.";
        return;
    }

    recognition = new SpeechRecognition();
    recognition.lang = getLanguage();
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = function () {
        document.getElementById("voiceStatus").textContent =
            "Listening... Speak now.";
    };

    recognition.onresult = function (event) {
        const spokenText = event.results[0][0].transcript;

        document.getElementById("userInput").value = spokenText;

        document.getElementById("voiceStatus").textContent =
            "Speech captured successfully.";

        sendMessage();
    };

    recognition.onerror = function (event) {
        document.getElementById("voiceStatus").textContent =
            "Voice error: " + event.error;
    };

    recognition.start();
}

function stopListening() {
    if (recognition) {
        recognition.stop();
    }

    document.getElementById("voiceStatus").textContent =
        "Voice input stopped.";
}

function stopSpeaking() {
    window.speechSynthesis.cancel();
}

function speakMessage(message) {
    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(message);
    speech.lang = getLanguage();
    speech.rate = 0.9;

    window.speechSynthesis.speak(speech);
}

async function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();

    if (!message) return;

    addMessage(message, "user");
    input.value = "";

    const loadingMessage = addMessage(
        "VyapaarMitra is thinking...",
        "bot"
    );

    document.getElementById("voiceStatus").textContent =
        "Connecting to Gemini AI...";

    // Build history including the latest user message
    const updatedHistory = [
        ...conversationHistory,
        { role: "user", content: message }
    ];

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                history: updatedHistory
            })
        });

        const data = await response.json();

        if (!response.ok) {
            loadingMessage.textContent =
                data.reply || "The AI service is temporarily unavailable.";

            document.getElementById("voiceStatus").textContent =
                "AI service error.";

            return;
        }

        const reply = data.reply || "Sorry, no response received.";

        loadingMessage.textContent = reply;

        // Save both user and assistant messages
        conversationHistory = [
            ...updatedHistory,
            { role: "model", content: reply }
        ];

        speakMessage(reply);

        document.getElementById("voiceStatus").textContent =
            "Gemini response received.";

    } catch (error) {
        console.error("Chat error:", error);

        loadingMessage.textContent =
            "Unable to connect to the AI service. Please try again.";

        document.getElementById("voiceStatus").textContent =
            "Connection error.";
    }
}

// Send message when Enter is pressed
document.getElementById("userInput").addEventListener(
    "keydown",
    function (event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    }
);
