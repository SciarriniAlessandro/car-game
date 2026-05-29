import { Lobby } from "../models/lobby.js";

export class LobbyManager {
    constructor() {
        this.lobbies = {};
    }
    create_lobby() {
        let id = `lobby_${Date.now()}`;
        while (this.lobbies[id] !== undefined) {
            id = `lobby_${Date.now()}`;
        }
        const lobby = new Lobby(id);
        this.lobbies[id] = lobby;
        return lobby;
    }
    destroy_lobby(id) {
        if (this.lobbies[id] === undefined) {
            return 0;
        }
        delete this.lobbies[id];
        return 1;
    }
    find_available_lobby() {
        return Object.values(this.lobbies).find(lobby => Object.values(lobby.users).length < lobby.MAX_LOBBY_SLOTS);
    }
    
}