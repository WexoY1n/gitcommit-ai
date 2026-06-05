const statusBox = document.getElementById('statusBox');
const sampleBtn = document.getElementById('sampleBtn');
const generateBtn = document.getElementById('generateBtn');
const copyBtn = document.getElementById('copyBtn');
const diffInput = document.getElementById('diffInput');
const ticketInput = document.getElementById('ticket');
const errorBox = document.getElementById('errorBox');
const messageOutput = document.getElementById('messageOutput');
const modeOutput = document.getElementById('modeOutput');
const confidenceOutput = document.getElementById('confidenceOutput');
const filesOutput = document.getElementById('filesOutput');
const changesOutput = document.getElementById('changesOutput');
const rationaleOutput = document.getElementById('rationaleOutput');

async function refreshHealth() {
  const response = await fetch('/api/health');
  const data = await response.json();
  statusBox.textContent = `Generation mode: ${data.llm_mode}`;
  statusBox.classList.toggle('online', data.llm_configured);
}

async function loadSample() {
  const response = await fetch('/api/sample-diff');
  const data = await response.json();
  diffInput.value = data.sample;
}

async function generateCommit() {
  errorBox.hidden = true;
  generateBtn.disabled = true;
  generateBtn.textContent = 'Generating...';
  try {
    const response = await fetch('/api/commit', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({diff: diffInput.value, ticket: ticketInput.value})
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Generation failed');
    }
    messageOutput.textContent = data.message;
    modeOutput.textContent = data.ai_mode;
    confidenceOutput.textContent = `${Math.round(data.confidence * 100)}%`;
    filesOutput.textContent = (data.changed_files || []).length || '-';
    changesOutput.textContent = `+${data.additions || 0}/-${data.deletions || 0}`;
    rationaleOutput.textContent = data.rationale;
  } catch (error) {
    errorBox.hidden = false;
    errorBox.textContent = error.message;
  } finally {
    generateBtn.disabled = false;
    generateBtn.textContent = 'Generate Commit Message';
  }
}

async function copyMessage() {
  await navigator.clipboard.writeText(messageOutput.textContent);
  copyBtn.textContent = 'Copied';
  setTimeout(() => { copyBtn.textContent = 'Copy message'; }, 1200);
}

sampleBtn.addEventListener('click', loadSample);
generateBtn.addEventListener('click', generateCommit);
copyBtn.addEventListener('click', copyMessage);
refreshHealth();
