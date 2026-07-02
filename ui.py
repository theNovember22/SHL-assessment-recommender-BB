HOME_HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>SHL Assessment Recommender</title>
  <style>
    :root {
      color-scheme: light;
      --bg: #eef3f7;
      --surface: #ffffff;
      --surface-2: #f8fafc;
      --ink: #13202f;
      --muted: #667587;
      --line: #dbe4ec;
      --teal: #0a6f7a;
      --teal-dark: #07535d;
      --blue: #2258a8;
      --green: #18845f;
      --amber: #a76200;
      --shadow: 0 20px 45px rgba(20, 37, 54, .12);
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      background:
        linear-gradient(135deg, rgba(10, 111, 122, .12), transparent 30%),
        linear-gradient(315deg, rgba(34, 88, 168, .12), transparent 28%),
        var(--bg);
      color: var(--ink);
      font: 15px/1.5 Arial, Helvetica, sans-serif;
    }

    button,
    textarea {
      font: inherit;
    }

    .app {
      display: grid;
      grid-template-columns: 280px minmax(0, 1fr) 360px;
      gap: 18px;
      width: min(1480px, calc(100vw - 32px));
      min-height: calc(100vh - 32px);
      margin: 16px auto;
    }

    .rail,
    .workspace,
    .results {
      background: rgba(255, 255, 255, .92);
      border: 1px solid rgba(219, 228, 236, .92);
      border-radius: 8px;
      box-shadow: var(--shadow);
      min-width: 0;
    }

    .rail {
      display: flex;
      flex-direction: column;
      padding: 22px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 28px;
    }

    .mark {
      display: grid;
      place-items: center;
      width: 44px;
      height: 44px;
      border-radius: 8px;
      background: var(--teal);
      color: #fff;
      font-weight: 800;
    }

    h1,
    h2,
    h3,
    p {
      margin-top: 0;
    }

    h1 {
      margin-bottom: 2px;
      font-size: 20px;
      line-height: 1.15;
      letter-spacing: 0;
    }

    .muted {
      color: var(--muted);
    }

    .small {
      font-size: 13px;
    }

    .nav-title {
      margin: 22px 0 10px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
    }

    .pill-list {
      display: grid;
      gap: 8px;
    }

    .pill {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 12px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--surface-2);
      color: var(--ink);
      text-align: left;
      cursor: pointer;
    }

    .pill:hover {
      border-color: rgba(10, 111, 122, .55);
      background: #edf8f9;
    }

    .pill span:last-child {
      color: var(--muted);
      font-size: 12px;
      white-space: nowrap;
    }

    .health {
      display: grid;
      gap: 10px;
      margin-top: auto;
      padding-top: 22px;
    }

    .health-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      color: var(--muted);
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      color: var(--green);
      font-size: 13px;
      font-weight: 700;
    }

    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: currentColor;
    }

    .workspace {
      display: grid;
      grid-template-rows: auto 1fr auto;
      overflow: hidden;
    }

    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 18px 22px;
      border-bottom: 1px solid var(--line);
      background: rgba(248, 250, 252, .78);
    }

    .topbar h2 {
      margin-bottom: 2px;
      font-size: 22px;
      letter-spacing: 0;
    }

    .actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }

    .icon-button {
      min-height: 40px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--surface);
      color: var(--ink);
      padding: 0 13px;
      cursor: pointer;
    }

    .icon-button:hover {
      border-color: rgba(34, 88, 168, .45);
      background: #f1f6ff;
    }

    .chat {
      overflow: auto;
      padding: 22px;
      background:
        linear-gradient(180deg, rgba(255,255,255,.6), rgba(248,250,252,.88)),
        var(--surface-2);
    }

    .message {
      display: grid;
      grid-template-columns: 38px minmax(0, 1fr);
      gap: 12px;
      max-width: 920px;
      margin-bottom: 16px;
    }

    .message.user {
      grid-template-columns: minmax(0, 1fr) 38px;
      margin-left: auto;
    }

    .avatar {
      display: grid;
      place-items: center;
      width: 38px;
      height: 38px;
      border-radius: 8px;
      background: #dceef1;
      color: var(--teal-dark);
      font-weight: 800;
    }

    .message.user .avatar {
      grid-column: 2;
      background: #e8eef9;
      color: var(--blue);
    }

    .bubble {
      min-width: 0;
      padding: 14px 15px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--surface);
    }

    .message.user .bubble {
      grid-column: 1;
      grid-row: 1;
      background: #eef6f7;
      border-color: #c9e2e6;
    }

    .speaker {
      display: block;
      margin-bottom: 6px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
    }

    .composer {
      display: grid;
      gap: 12px;
      padding: 16px;
      border-top: 1px solid var(--line);
      background: var(--surface);
    }

    .input-wrap {
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 12px;
      align-items: end;
    }

    textarea {
      width: 100%;
      min-height: 58px;
      max-height: 160px;
      resize: vertical;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px 15px;
      background: var(--surface-2);
      color: var(--ink);
      outline: none;
    }

    textarea:focus {
      border-color: rgba(10, 111, 122, .72);
      box-shadow: 0 0 0 3px rgba(10, 111, 122, .14);
    }

    .send {
      height: 58px;
      border: 0;
      border-radius: 8px;
      background: var(--teal);
      color: #fff;
      padding: 0 22px;
      font-weight: 800;
      cursor: pointer;
    }

    .send:hover {
      background: var(--teal-dark);
    }

    .send:disabled {
      cursor: wait;
      opacity: .7;
    }

    .results {
      display: grid;
      grid-template-rows: auto 1fr;
      overflow: hidden;
    }

    .results-head {
      padding: 20px 20px 16px;
      border-bottom: 1px solid var(--line);
      background: rgba(248, 250, 252, .78);
    }

    .results-head h2 {
      margin-bottom: 3px;
      font-size: 20px;
      letter-spacing: 0;
    }

    .result-list {
      overflow: auto;
      padding: 16px;
    }

    .empty {
      display: grid;
      place-items: center;
      min-height: 260px;
      color: var(--muted);
      text-align: center;
      border: 1px dashed var(--line);
      border-radius: 8px;
      background: var(--surface-2);
      padding: 22px;
    }

    .card {
      display: grid;
      gap: 10px;
      margin-bottom: 12px;
      padding: 14px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--surface);
    }

    .card a {
      color: var(--blue);
      font-weight: 800;
      text-decoration: none;
    }

    .card a:hover {
      text-decoration: underline;
    }

    .meta-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px;
    }

    .meta {
      min-width: 0;
      padding: 8px 9px;
      border-radius: 8px;
      background: var(--surface-2);
      color: var(--muted);
      font-size: 12px;
    }

    .meta strong {
      display: block;
      color: var(--ink);
      font-size: 13px;
      overflow-wrap: anywhere;
    }

    .toast {
      display: none;
      color: var(--amber);
      font-size: 13px;
      font-weight: 700;
    }

    .toast.show {
      display: block;
    }

    @media (max-width: 1180px) {
      .app {
        grid-template-columns: 240px minmax(0, 1fr);
      }

      .results {
        grid-column: 1 / -1;
        min-height: 380px;
      }
    }

    @media (max-width: 760px) {
      .app {
        grid-template-columns: 1fr;
        width: min(100vw - 20px, 720px);
        margin: 10px auto;
      }

      .rail {
        gap: 12px;
      }

      .health {
        margin-top: 0;
      }

      .topbar,
      .input-wrap {
        grid-template-columns: 1fr;
      }

      .topbar {
        align-items: flex-start;
      }

      .actions {
        justify-content: flex-start;
      }

      .input-wrap {
        display: grid;
      }

      .send {
        width: 100%;
      }
    }
  </style>
</head>
<body>
  <div class="app">
    <aside class="rail">
      <div class="brand">
        <div class="mark">SHL</div>
        <div>
          <h1>Assessment Recommender</h1>
          <div class="muted small">Catalog-grounded shortlists</div>
        </div>
      </div>

      <div class="nav-title">Conversation starters</div>
      <div class="pill-list">
        <button class="pill" data-prompt="Hiring a mid-level Java backend developer who works with stakeholders">
          <span>Java backend role</span>
          <span>K tests</span>
        </button>
        <button class="pill" data-prompt="I need assessments for an entry level customer support representative">
          <span>Support hiring</span>
          <span>A/P fit</span>
        </button>
        <button class="pill" data-prompt="Compare OPQ and Verify assessments for a manager role">
          <span>Compare options</span>
          <span>Grounded</span>
        </button>
      </div>

      <div class="nav-title">API contract</div>
      <div class="pill-list">
        <div class="pill"><span>GET /health</span><span>200</span></div>
        <div class="pill"><span>POST /chat</span><span>stateless</span></div>
        <div class="pill"><span>Recommendations</span><span>1-10</span></div>
      </div>

      <div class="health">
        <div class="health-row">
          <span>Service</span>
          <span class="badge"><span class="dot"></span><span id="healthText">Checking</span></span>
        </div>
        <div class="health-row">
          <span>Catalog source</span>
          <span class="muted">SHL CSV</span>
        </div>
      </div>
    </aside>

    <main class="workspace">
      <header class="topbar">
        <div>
          <h2>Hiring Need</h2>
          <div class="muted small">The full message history is sent on each request.</div>
        </div>
        <div class="actions">
          <button class="icon-button" id="clear" type="button">Clear</button>
          <button class="icon-button" id="copyJson" type="button">Copy JSON</button>
        </div>
      </header>

      <section id="chat" class="chat" aria-live="polite">
        <article class="message">
          <div class="avatar">A</div>
          <div class="bubble">
            <span class="speaker">Assistant</span>
            Share the role, seniority, and skills you want to assess.
          </div>
        </article>
      </section>

      <form id="form" class="composer">
        <div class="toast" id="toast">Copied latest API response.</div>
        <div class="input-wrap">
          <textarea id="input" placeholder="Example: Hiring a mid-level Java backend developer who works with stakeholders" required></textarea>
          <button class="send" id="send" type="submit">Send</button>
        </div>
      </form>
    </main>

    <aside class="results">
      <div class="results-head">
        <h2>Shortlist</h2>
        <div class="muted small"><span id="count">0</span> catalog matches selected</div>
      </div>
      <section class="result-list" id="results">
        <div class="empty">Recommendations will appear here after the agent has enough context.</div>
      </section>
    </aside>
  </div>

  <script>
    const chat = document.querySelector("#chat");
    const form = document.querySelector("#form");
    const input = document.querySelector("#input");
    const send = document.querySelector("#send");
    const clear = document.querySelector("#clear");
    const copyJson = document.querySelector("#copyJson");
    const results = document.querySelector("#results");
    const count = document.querySelector("#count");
    const toast = document.querySelector("#toast");
    const healthText = document.querySelector("#healthText");
    const messages = [];
    let latestResponse = null;

    function escapeHtml(value) {
      return String(value || "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
      }[char]));
    }

    function addMessage(role, text) {
      const item = document.createElement("article");
      item.className = `message ${role === "user" ? "user" : ""}`;
      const avatar = role === "user" ? "Y" : "A";
      const label = role === "user" ? "You" : "Assistant";
      item.innerHTML = `
        <div class="avatar">${avatar}</div>
        <div class="bubble">
          <span class="speaker">${label}</span>
          <div>${escapeHtml(text)}</div>
        </div>
      `;
      chat.appendChild(item);
      chat.scrollTop = chat.scrollHeight;
    }

    function renderResults(items) {
      count.textContent = items.length;

      if (!items.length) {
        results.innerHTML = '<div class="empty">No committed shortlist yet.</div>';
        return;
      }

      results.innerHTML = items.map((item, index) => `
        <article class="card">
          <div class="small muted">Recommendation ${index + 1}</div>
          <a href="${escapeHtml(item.url)}" target="_blank" rel="noreferrer">${escapeHtml(item.name)}</a>
          <div class="meta-grid">
            <div class="meta">Type<strong>${escapeHtml(item.test_type || "N/A")}</strong></div>
            <div class="meta">Duration<strong>${escapeHtml(item.duration || "N/A")}</strong></div>
            <div class="meta">Remote<strong>${escapeHtml(item.remote_testing || "N/A")}</strong></div>
            <div class="meta">Adaptive<strong>${escapeHtml(item.adaptive_irt || "N/A")}</strong></div>
          </div>
        </article>
      `).join("");
    }

    async function sendMessage(content) {
      messages.push({ role: "user", content });
      addMessage("user", content);
      input.value = "";
      send.disabled = true;

      try {
        const response = await fetch("/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ messages })
        });

        latestResponse = await response.json();
        messages.push({ role: "assistant", content: latestResponse.reply });
        addMessage("assistant", latestResponse.reply);
        renderResults(latestResponse.recommendations || []);
      } catch (error) {
        addMessage("assistant", "The API call failed. Check the server process and try again.");
      } finally {
        send.disabled = false;
        input.focus();
      }
    }

    form.addEventListener("submit", event => {
      event.preventDefault();
      const content = input.value.trim();
      if (content) sendMessage(content);
    });

    document.querySelectorAll("[data-prompt]").forEach(button => {
      button.addEventListener("click", () => {
        input.value = button.dataset.prompt;
        input.focus();
      });
    });

    clear.addEventListener("click", () => {
      messages.length = 0;
      latestResponse = null;
      chat.innerHTML = `
        <article class="message">
          <div class="avatar">A</div>
          <div class="bubble">
            <span class="speaker">Assistant</span>
            Share the role, seniority, and skills you want to assess.
          </div>
        </article>
      `;
      renderResults([]);
      input.focus();
    });

    copyJson.addEventListener("click", async () => {
      if (!latestResponse) return;
      await navigator.clipboard.writeText(JSON.stringify(latestResponse, null, 2));
      toast.classList.add("show");
      setTimeout(() => toast.classList.remove("show"), 1800);
    });

    fetch("/health")
      .then(response => response.json())
      .then(data => {
        healthText.textContent = data.status === "ok" ? "Ready" : "Check";
      })
      .catch(() => {
        healthText.textContent = "Offline";
      });
  </script>
</body>
</html>
"""
