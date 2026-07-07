/**
 * UI State Management
 */
export class UIState {
    constructor() {
        this.selectedAgent = null;
    }

    selectAgent(agent) {
        this.selectedAgent = agent;
        this.updateDetails();
    }

    updateDetails() {
        const detailsEl = document.getElementById('agent-details');
        if (!detailsEl) return;

        if (!this.selectedAgent) {
            detailsEl.innerHTML = '<p>Select an agent to see details.</p>';
            return;
        }

        const agent = this.selectedAgent;
        detailsEl.innerHTML = `
            <div style="color: ${agent.color || '#fff'}; font-weight: bold; border-bottom: 1px solid #555; margin-bottom: 5px;">
                ${agent.name} [ID: ${agent.id}]
            </div>
            <div>Trait: ${agent.trait}</div>
            <div>Mood: ${agent.mood}</div>
            <div>Action: ${agent.lastAction}</div>
            <div style="margin-top: 5px;">
                Health: <div style="display:inline-block; width: 60px; height: 8px; background: #444;"><div style="width: ${agent.health}%; height: 100%; background: #f44;"></div></div>
            </div>
            <div>
                Energy: <div style="display:inline-block; width: 60px; height: 8px; background: #444;"><div style="width: ${agent.energy}%; height: 100%; background: #4f4;"></div></div>
            </div>
            <div style="margin-top: 10px; font-size: 11px; border-top: 1px solid #444;">
                <strong>History:</strong>
                ${agent.history.slice(-5).map(h => `<div style="color: #aaa;">- ${h.event}</div>`).join('')}
            </div>
            <div style="margin-top: 10px;">
                <button id="btn-mock-talk" style="width: 100%; cursor: pointer;">Send Mock Message</button>
            </div>
        `;
        
        // Add event listener for the button
        const btn = document.getElementById('btn-mock-talk');
        if (btn) {
            btn.onclick = () => {
                window.dispatchEvent(new CustomEvent('ui-agent-action', { 
                    detail: { agentId: agent.id, action: 'talk' } 
                }));
            };
        }
    }
}
