import { LobbyManager } from "./../managers/lobbies_manager.js";
import { update_car } from "./../core/engine.js";

import { Server } from "socket.io";
import { createServer } from "http";

export class WSServer {
    
    constructor(PORT = 3000) {
        this.lobby_manager = new LobbyManager();
        this.PORT = PORT;
        this.httpServer = createServer();
        this.io = new Server(this.httpServer, {
            cors: {
                origin: "*",
                methods: ["GET", "POST"]
            }
        });
    }
    
    async run() {
        this.httpServer.listen(this.PORT, () => {
            console.log(`Server in ascolto sulla porta ${this.PORT}`);
        });
        this.io.on("connection", (socket) => this.socket(socket));
    }

    socket(socket) {
        
        console.log(`Giocatore connesso: ${socket.id}`);
        
        let lobby = this.lobby_manager.find_available_lobby() ?? this.lobby_manager.create_lobby();
        lobby.add_user(socket.id);
        
        socket.join(lobby.id);
        socket.lobbyId = lobby.id;
        
        console.log(`Giocatore ${socket.id} entrato in ${lobby.id}`);
        
        socket.emit("joined_lobby", {
            lobbyId: lobby.id,
            players: lobby.users,
            myId: socket.id,
            mapName: lobby.map["name"]
        });
        
        socket.to(lobby.id).emit("player_join", {
            lobbyId: lobby.id,
            players: lobby.users,
            playerId: socket.id
        });

        socket.on("r", (value) => {
            let car = lobby.users[socket.id]["car"];
            let params = car["params"];
            if (value.keyboard.up > 0) {
                params["speed_target"] = Math.min(200, params["speed_target"] + 80 * value["dt"]);
            } else if (value.keyboard.down > 0) {
                params["speed_target"] = Math.max(-200, params["speed_target"] - 80 * value["dt"]);
            } else {
                if (Math.abs(params["speed_target"]) < 5) {
                    params["speed_target"] = 0.0;
                } else {
                    params["speed_target"] -= 40 * value["dt"] * ((params["speed_target"] > 0)? 1 : -1);
                }
            }
            if (value.keyboard.left && !value.keyboard.right) {
                params["steer_target"] = Math.min(45, params["steer_target"] + 60 * value["dt"]);
            } else if (!value.keyboard.left && value.keyboard.right) {
                params["steer_target"] = Math.max(-45, params["steer_target"] - 60 * value["dt"]);
            } else {
                if (Math.abs(params["steer_target"]) < 2) {
                    params["steer_target"] = 0.0;
                } else {
                    params["steer_target"] -= 80 * value["dt"] * ((params["steer_target"] > 0)? 1 : -1);
                }
            }
            update_car(car, value["dt"]);
            this.io.to(lobby.id).emit("update", lobby.users[socket.id]);
        });
        
        socket.on("disconnect", () => this.disconnection(socket, lobby));
        
    }

    disconnection(socket, lobby) {
        console.log(`Giocatore disconnessso: ${socket.id}`);
        
        delete lobby.users[socket.id];

        if (Object.keys(lobby.users).length === 0) {
            this.lobby_manager.destroy_lobby(lobby.id);
            // delete lobby;
            console.log(`Lobby eliminata`);
        } else {
            this.io.to(lobby.id).emit("player_left", {
                playerId: socket.id,
                players: lobby.users
            });
        }
    }
}