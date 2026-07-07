/**
 * Mock XMPP Client for Agent Simulation
 * This layer will later be replaced by a real XMPP library (like Strophe.js or Converse.js)
 */
import { MessageTypes, createMessage } from './message-types.js';

class XMPPClient {
    constructor() {
        this.listeners = {
            message: [],
            presence: [],
            system: []
        };
        this.connected = false;
        this.agentId = null;
    }

    connect(agentId) {
        this.agentId = agentId;
        this.connected = true;
        console.log(`[XMPP] Agent ${agentId} connected (Mock)`);
        this.emit('system', { event: 'connected', agentId });
        this.updatePresence(agentId, 'online');
    }

    disconnect() {
        console.log(`[XMPP] Agent ${this.agentId} disconnected`);
        this.connected = false;
        this.emit('system', { event: 'disconnected', agentId: this.agentId });
    }

    sendMessage(to, type, payload) {
        if (!this.connected) return;
        const msg = createMessage(this.agentId, to, type, payload);
        console.log(`[XMPP] Sending ${type} from ${this.agentId} to ${to}:`, payload);
        
        // In mock mode, we just "broadcast" to all local listeners
        // Real XMPP would send to the server
        window.dispatchEvent(new CustomEvent('xmpp-message-sent', { detail: msg }));
        
        // Simulate receiving if it's a broadcast or specifically for someone
        // For the mock, we'll let a "Mock Server" handle the routing
    }

    updatePresence(agentId, presence) {
        if (!this.connected) return;
        const payload = { agentId, presence, timestamp: Date.now() };
        this.emit('presence', payload);
        window.dispatchEvent(new CustomEvent('xmpp-presence-update', { detail: payload }));
    }

    onMessage(callback) { this.listeners.message.push(callback); }
    onPresence(callback) { this.listeners.presence.push(callback); }
    onSystemEvent(callback) { this.listeners.system.push(callback); }

    emit(event, data) {
        if (this.listeners[event]) {
            this.listeners[event].forEach(cb => cb(data));
        }
    }

    // Helper to handle incoming mock messages
    handleIncomingMessage(msg) {
        if (msg.to === this.agentId || msg.to === 'all') {
            this.emit('message', msg);
        }
    }
}

export const xmppClient = new XMPPClient();

// Global Mock Server to route messages between local clients in the same window
window.addEventListener('xmpp-message-sent', (e) => {
    const msg = e.detail;
    // Simulate delay
    setTimeout(() => {
        // In a real app, the server would send this to the specific client
        // Here we just trigger a global event that clients can listen to
        window.dispatchEvent(new CustomEvent('xmpp-message-received', { detail: msg }));
    }, 100);
});
