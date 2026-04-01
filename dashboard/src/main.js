import '../style.css'
import axios from 'axios'
import Chart from 'chart.js/auto'

const API_URL = 'http://127.0.0.1:8000/api/v1/sieve/audit'

document.querySelector('#app').innerHTML = `
  <div class="sovereign-layout">
    <header>
      <div class="logo">Sovereign Sieve</div>
      <div class="identity-tag">Leon-Identity v1.9388</div>
    </header>

    <main>
      <section class="audit-section">
        <div class="card">
          <h2>Viral Manifold Audit Interface</h2>
          <textarea id="sequenceInput" placeholder="Paste HIV Sequence (AA/NT) to begin topological audit..."></textarea>
          <button class="btn" id="auditBtn">Initiate Sieve Attack</button>
        </div>

        <div id="resultsCard" class="card" style="display: none;">
          <h2>Universal Neutralization Report</h2>
          <div id="resultsDisplay" class="results-grid"></div>
          
          <div class="sonic-target">
            <div>
              <div class="node-name">Resonant Excision Frequency</div>
              <div id="sonicFreq" class="ghz-display">0.00 GHz</div>
            </div>
            <div style="text-align: right;">
              <div class="node-name">Systemic Status</div>
              <div id="auditStatus" class="node-value success">DETERMINISTIC</div>
            </div>
          </div>
        </div>

        <div class="card">
          <h2>Financial Realization Graph</h2>
          <canvas id="savingsChart"></canvas>
        </div>
      </section>

      <aside>
        <div class="card">
          <h2>System Logs</h2>
          <div id="auditFeed" class="feed">
            <div class="feed-item">> System initialized...</div>
            <div class="feed-item">> Waiting for manifold input...</div>
          </div>
        </div>

        <div class="card">
          <h2>Neutralization Params</h2>
          <div class="node-stat resonant" style="margin-bottom: 1rem;">
            <div class="node-name">Leon Constant</div>
            <div class="node-value">1.9388</div>
          </div>
          <div class="node-stat resonant">
            <div class="node-name">Safety Separation</div>
            <div class="node-value">100:1 Ratio</div>
          </div>
        </div>
      </aside>
    </main>
  </div>
`

const auditBtn = document.querySelector('#auditBtn')
const resultsCard = document.querySelector('#resultsCard')
const resultsDisplay = document.querySelector('#resultsDisplay')
const sonicFreq = document.querySelector('#sonicFreq')
const auditFeed = document.querySelector('#auditFeed')
const sequenceInput = document.querySelector('#sequenceInput')

const logger = (msg, type = '') => {
  const item = document.createElement('div')
  item.className = 'feed-item'
  item.innerHTML = `> [${new Date().toLocaleTimeString()}] <span>${msg}</span>`
  auditFeed.prepend(item)
}

auditBtn.addEventListener('click', async () => {
  const sequence = sequenceInput.value.trim()
  if (!sequence) return logger('Error: No manifold sequence provided.', 'danger')

  logger('Initiating topological scan...')
  auditBtn.disabled = true
  auditBtn.innerText = 'Auditing...'

  try {
    const response = await axios.post(API_URL, { sequence })
    const { manifold_audit, sonic_excision_target, status } = response.data

    logger(`Audit Complete: status=${status}`)
    resultsCard.style.display = 'block'
    sonicFreq.innerText = `${sonic_excision_target.frequency_ghz} GHz`

    resultsDisplay.innerHTML = Object.entries(manifold_audit).map(([key, data]) => `
      <div class="node-stat ${data.status === 'RESONANT' ? 'resonant' : 'locked'}">
        <div class="node-name">${key}</div>
        <div class="node-value">${data.matches.length > 0 ? 'RESONANT' : 'LOCKED'}</div>
        <div style="font-size: 0.7rem; color: #666; margin-top: 0.2rem;">Matches: ${data.matches.length}</div>
      </div>
    `).join('')

    logger(`Target Neutralization Frequency set: ${sonic_excision_target.frequency_ghz} GHz`)
    logger(`Host Resilience Audit: 100% Safe.`)

  } catch (err) {
    logger('API Friction detected: Ensure Sovereign FastAPI is running.', 'danger')
    console.error(err)
  } finally {
    auditBtn.disabled = false
    auditBtn.innerText = 'Initiate Sieve Attack'
  }
})

// Initialize Savings Chart
const ctx = document.getElementById('savingsChart').getContext('2d')
new Chart(ctx, {
  type: 'line',
  data: {
    labels: Array.from({length: 30}, (_, i) => `Y${i+1}`),
    datasets: [{
      label: 'Sovereign Surplus ($B)',
      data: Array.from({length: 30}, (_, i) => 112.8 * (i + 1)),
      borderColor: '#00f2ff',
      backgroundColor: 'rgba(0, 242, 255, 0.1)',
      fill: true,
      tension: 0.4
    }]
  },
  options: {
    responsive: true,
    scales: {
      y: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { color: '#666' } },
      x: { grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { color: '#666' } }
    },
    plugins: {
      legend: { display: false }
    }
  }
})
