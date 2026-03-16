const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const typingIndicator = document.getElementById('typingIndicator');
const quickReplies = document.getElementById('quickReplies');
const symptomTags = document.getElementById('symptomTags');
const symptomsPanel = document.getElementById('symptomsPanel');
const welcomeScreen = document.getElementById('welcomeScreen');

let sessionStarted = false;

// Auto-start chat on load
window.onload = () => {
  startChat();
};

async function startChat() {
  try {
    const res = await fetch('/api/start', { method: 'POST' });
    const data = await res.json();
    addBotMessage(data.message, data);
    sessionStarted = true;
  } catch (e) {
    console.error('Failed to start chat:', e);
  }
}

async function sendMessage() {
  const text = messageInput.value.trim();
  if (!text || sendBtn.disabled) return;

  if (!sessionStarted) { startChat(); return; }

  hideWelcome();
  addUserMessage(text);
  messageInput.value = '';
  autoResize(messageInput);
  clearQuickReplies();
  setLoading(true);

  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text })
    });
    const data = await res.json();

    await sleep(800); // Natural typing delay
    setLoading(false);

    if (data.error) {
      addBotMessage('⚠️ ' + data.error, data);
    } else {
      if (data.type === 'prediction') {
        addPredictionCard(data);
        showQuickReplies(['✅ Yes', '❌ No']);
      } else {
        addBotMessage(data.message, data);
        if (data.type === 'followup') {
          showQuickReplies(['Yes', 'No', 'Sometimes']);
        }
      }
      updateSymptoms(data.symptoms || []);
    }
  } catch (e) {
    setLoading(false);
    addBotMessage('⚠️ Connection error. Please try again.', {});
  }
}

function addUserMessage(text) {
  const row = document.createElement('div');
  row.className = 'message-row user';
  row.innerHTML = `<div class="message-bubble user">${escapeHtml(text)}</div>`;
  chatMessages.appendChild(row);
  scrollBottom();
}

function addBotMessage(text, data) {
  hideWelcome();
  const row = document.createElement('div');
  row.className = 'message-row';
  row.innerHTML = `
    <div class="bot-avatar-tiny">🤖</div>
    <div class="message-bubble bot">${formatMarkdown(text)}</div>
  `;
  chatMessages.appendChild(row);
  scrollBottom();
}

function addPredictionCard(data) {
  hideWelcome();
  const predictions = data.predictions || [];
  if (!predictions.length) { addBotMessage(data.message, data); return; }

  const top = predictions[0];
  const confidence = top.confidence;
  const confColor = confidence >= 70 ? '#ef4444' : confidence >= 40 ? '#f59e0b' : '#10b981';

  let othersHtml = '';
  if (predictions.length > 1) {
    othersHtml = `<div class="pred-body"><div class="pred-other-title">Other Possibilities</div>` +
      predictions.slice(1).map(p => `
        <div class="other-disease">
          <span class="other-name">${p.disease}</span>
          <span class="other-conf">${p.confidence}%</span>
        </div>`).join('') + `</div>`;
  }

  const precautions = data.precautions || [];
  const precHtml = precautions.slice(0, 4).map(p =>
    `<div class="prec-item"><span class="prec-icon">✓</span><span>${p}</span></div>`
  ).join('');

  const card = document.createElement('div');
  card.className = 'prediction-card';
  card.innerHTML = `
    <div class="pred-header">
      <div class="pred-title">🔬 Analysis Result</div>
      <div class="pred-disease">${top.disease}</div>
      <div class="confidence-bar-wrap">
        <label><span>Confidence Score</span><span>${confidence}%</span></label>
        <div class="confidence-bar">
          <div class="confidence-fill" id="confFill_${Date.now()}" style="width:0%; background: linear-gradient(90deg, ${confColor}, ${confColor}88)"></div>
        </div>
      </div>
    </div>
    ${othersHtml}
    <div class="precautions-section">
      <div class="prec-title">💊 Recommended Precautions</div>
      ${precHtml}
      <div class="disclaimer-text">⚠️ This is an AI pre-screening tool — NOT a medical diagnosis. Please consult a qualified doctor.</div>
    </div>
  `;
  chatMessages.appendChild(card);
  scrollBottom();

  // Animate confidence bar
  setTimeout(() => {
    const fill = card.querySelector('.confidence-fill');
    if (fill) fill.style.width = confidence + '%';
  }, 300);

  // Add quick reply
  const askRow = document.createElement('div');
  askRow.className = 'message-row';
  askRow.innerHTML = `<div class="bot-avatar-tiny">🤖</div><div class="message-bubble bot">Would you like to check for another condition?</div>`;
  chatMessages.appendChild(askRow);
  scrollBottom();
}

function sendExample(text) {
  messageInput.value = text;
  sendMessage();
}

function sendQuickReply(text) {
  messageInput.value = text;
  sendMessage();
}

function showQuickReplies(options) {
  quickReplies.innerHTML = '';
  options.forEach(opt => {
    const btn = document.createElement('button');
    btn.className = 'quick-reply-btn' + (opt.toLowerCase().includes('yes') ? ' yes' : opt.toLowerCase().includes('no') ? ' no' : '');
    btn.textContent = opt;
    const cleanOpt = opt.replace(/[✅❌]/g, '').trim();
    btn.onclick = () => sendQuickReply(cleanOpt);
    quickReplies.appendChild(btn);
  });
}

function clearQuickReplies() { quickReplies.innerHTML = ''; }

function updateSymptoms(symptoms) {
  if (!symptoms || symptoms.length === 0) return;
  symptomsPanel.style.display = 'block';
  symptomTags.innerHTML = symptoms.map(s =>
    `<span class="symptom-tag">${s.replace(/_/g, ' ')}</span>`
  ).join('');
}

function hideWelcome() {
  if (welcomeScreen) welcomeScreen.style.display = 'none';
}

function setLoading(loading) {
  sendBtn.disabled = loading;
  typingIndicator.style.display = loading ? 'flex' : 'none';
  if (loading) scrollBottom();
}

function scrollBottom() {
  setTimeout(() => {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }, 50);
}

function handleKeydown(e) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
}

function autoResize(el) {
  el.style.height = 'auto';
  el.style.height = Math.min(el.scrollHeight, 120) + 'px';
}

async function startNewChat() {
  await fetch('/api/reset', { method: 'POST' });
  chatMessages.innerHTML = '';
  if (welcomeScreen) {
    const ws = document.createElement('div');
    ws.id = 'welcomeScreen';
    ws.className = 'welcome-screen';
    ws.innerHTML = welcomeScreen.innerHTML;
    chatMessages.appendChild(ws);
  }
  symptomTags.innerHTML = '';
  symptomsPanel.style.display = 'none';
  clearQuickReplies();
  sessionStarted = false;
  startChat();
}

function toggleSidebar() {
  document.querySelector('.sidebar').classList.toggle('open');
}

function formatMarkdown(text) {
  if (!text) return '';
  return text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/```([\s\S]*?)```/g, '<code>$1</code>')
    .replace(/`(.*?)`/g, '<code>$1</code>')
    .replace(/✅|✓/g, '<span style="color:#10b981">✓</span>')
    .replace(/⚠️/g, '<span style="color:#f59e0b">⚠️</span>')
    .replace(/\n/g, '<br>');
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.appendChild(document.createTextNode(text));
  return div.innerHTML;
}

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }
