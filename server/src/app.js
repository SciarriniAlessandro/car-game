import { WSServer } from "./services/socket.js"

export function main() {
    const wsSocket = new WSServer();
    wsSocket.run();
}