/**
 * Base Agent Model
 * This class represents the shared state and logic for agents in both simulations.
 */
import { MessageTypes } from './message-types.js';

export class BaseAgent {
    constructor(id, name, trait) {
        this.id = id;
        this.name = name;
        this.trait = trait;
        this.jid = `${name.toLowerCase()}_${id}@xmpp-sim.local`; // Future XMPP JID
        
        this.health = 100;
        this.energy = 100;
        this.mood = "Neutral";
        this.lastAction = "Spawned";
        this.relationships = {}; 
        this.history = [];
        
        this.presence = 'offline';
        this.lastMessage = null;
    }

    updatePresence(newPresence) {
        this.presence = newPresence;
    }

    addHistory(event) {
        this.history.push({
            timestamp: Date.now(),
            event: event
        });
        if (this.history.length > 20) this.history.shift();
    }

    receiveMessage(msg) {
        this.lastMessage = msg;
        this.addHistory(`Received ${msg.type} from ${msg.from}`);
        
        if (msg.type === MessageTypes.CHAT) {
            // Simple reaction logic could go here
            return `Reacted to: ${msg.payload.text}`;
        }
        return null;
    }
}
