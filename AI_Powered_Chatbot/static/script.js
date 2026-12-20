const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const sendButton = document.getElementById("sendButton");

function addMessage(text, sender, meta = "") {
  const row = document.createElement("div");
  row.className = `message-row ${sender}-row`;
  const bubble = document.createElement("div");
  bubble.className = `bubble ${sender}-bubble`;
  bubble.textContent = text;
  row.appendChild(bubble);
  messages.appendChild(row);
  if (meta) {
    const info = document.createElement("div");
    info.className = "message-meta";
    info.textContent = meta;
    row.appendChild(info);
  }
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(text) {
  const message = text.trim();
  if (!message) return;
  addMessage(message, "user");
  input.value = "";
  sendButton.disabled = true;
  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    addMessage(data.response, "bot", `Intent: ${data.intent} · Match score: ${data.confidence}`);
  } catch (error) {
    addMessage(error.message || "Unable to contact the server. Please try again.", "bot");
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});

document.querySelectorAll("[data-question]").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.dataset.question));
});

const modal = document.getElementById("historyModal");
document.getElementById("historyButton").addEventListener("click", async () => {
  modal.classList.remove("hidden");
  const content = document.getElementById("historyContent");
  content.textContent = "Loading...";
  try {
    const response = await fetch("/history");
    const data = await response.json();
    content.replaceChildren();
    if (!data.messages.length) {
      content.textContent = "No conversations have been saved yet.";
      return;
    }
    data.messages.forEach(item => {
      const entry = document.createElement("div");
      entry.className = "history-item";
      const user = document.createElement("div");
      user.textContent = `You: ${item.user_message}`;
      const bot = document.createElement("div");
      bot.textContent = `Bot: ${item.bot_response}`;
      const meta = document.createElement("small");
      meta.textContent = `${item.intent} · ${item.created_at}`;
      entry.append(user, bot, meta);
      content.appendChild(entry);
    });
  } catch {
    content.textContent = "Could not load conversation history.";
  }
});
document.getElementById("closeHistory").addEventListener("click", () => modal.classList.add("hidden"));
modal.addEventListener("click", event => {
  if (event.target === modal) modal.classList.add("hidden");
});
