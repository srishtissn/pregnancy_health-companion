async function sendMessage() {
    let message = document.getElementById("userInput").value.trim();
    let chatBox = document.getElementById("chatBox");

    if (message === "") return;

    // Add user message
    chatBox.innerHTML += `<div class="user"><b>You:</b> ${message}</div>`;

    // Clear input
    document.getElementById("userInput").value = "";

    // Send to backend
    let response = await fetch("/chatbot_api", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    });

    let data = await response.json();

    // Add bot message
    chatBox.innerHTML += `<div class="bot"><b>Bot:</b> ${data.reply}</div>`;

    // Auto scroll bottom
    chatBox.scrollTop = chatBox.scrollHeight;
}
