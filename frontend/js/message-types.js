/**
 * Message Types for Agent Communication
 */
export const MessageTypes = {
    CHAT: 'chat',
    PRESENCE: 'presence',
    SYSTEM: 'system',
    ACTION: 'action'
};

export const createMessage = (from, to, type, payload) => ({
    from,
    to,
    type,
    payload,
    timestamp: Date.now()
});
