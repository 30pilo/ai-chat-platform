

type Message = {
  role: string;
  content: string;
};

let messages: Message[] = [];

const app = document.querySelector<HTMLDivElement>("#app")!;

function render() {
  app.innerHTML = `
    <div style="display:flex; flex-direction:column; height:100vh;">

      <div id="chat" style="flex:1; padding:10px; overflow-y:auto;">
        ${messages
          .map(
            (m) => `
          <div style="text-align:${m.role === "user" ? "right" : "left"}; margin:5px;">
            <span style="padding:8px; display:inline-block; border-radius:8px; background:${
              m.role === "user" ? "#DCF8C6" : "#eee"
            }">
              ${m.content}
            </span>
          </div>
        `
          )
          .join("")}
      </div>

      <div style="display:flex; padding:10px; border-top:1px solid #ccc;">
        <input id="input" style="flex:1; padding:8px;" />
        <button id="send" style="margin-left:10px;">Send</button>
      </div>

    </div>
  `;

  const input = document.getElementById("input") as HTMLInputElement;
  const send = document.getElementById("send") as HTMLButtonElement;

  send.onclick = async () => {
    if (!input.value.trim()) return;

    const userText = input.value;

    messages.push({
      role: "user",
      content: userText,
    });

    input.value = "";
    render();

    const res = await fetch("http://127.0.0.1:8000/chats/1/messages", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        content: userText,
      }),
    });

    const data = await res.json();

    messages.push({
      role: "assistant",
      content: data.assistant_message.content,
    });

    render();
  };
}

render();