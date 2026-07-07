/**
 * Reusable Event Log for Agent Simulation
 */
export class EventLog {
    constructor(elementId) {
        this.el = document.getElementById(elementId);
    }

    log(message, type = 'info') {
        if (!this.el) return;
        
        const entry = document.createElement('div');
        entry.className = `log-entry log-${type}`;
        
        const time = new Date().toLocaleTimeString();
        entry.innerHTML = `<strong>[${time}]</strong> ${message}`;
        
        this.el.prepend(entry);
        
        // Limit log entries
        while (this.el.childNodes.length > 50) {
            this.el.removeChild(this.el.lastChild);
        }
    }

    clear() {
        if (this.el) this.el.innerHTML = '';
    }
}
