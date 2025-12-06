const ws = new WebSocket("ws://localhost:8000/ws/chat");
ws.onopen = () => console.log("WebSocket 연결 성공");
ws.onclose = () => console.log("WebSocket 연결 종료");
ws.onerror = (e) => console.error("WebSocket 오류", e);

document.getElementById("send-btn").addEventListener("click", () => {
    const input = document.getElementById("user-input");
    const msg = input.value.trim();
    if (!msg) return;
    const payload = { user_id: "user-1234", conversation_id: null, message: msg };
    ws.send(JSON.stringify(payload));
    addMessageToUI(msg, "user");
    input.value = "";
});

ws.onmessage = (event) => {
    try {
        const data = JSON.parse(event.data);
        addMessageToUI(data.content, data.role);
    } catch (e) {
        console.log("수신 데이터 처리 중 오류:", e);
    }
};

function addMessageToUI(content, role){
    const chatBox = document.getElementById("chat-box");
    const div = document.createElement("div");
    div.className = role === "user" ? "user-message" : "assistant-message";
    div.textContent = content;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}
