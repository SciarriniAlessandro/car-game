import socketio

class Socket:
    SERVER_URL = "http://localhost:3000"

    def __init__(self):
        self.sio = socketio.Client()
        self.state = {
            "lobby_id": None,
            "players": [],
            "my_id": None,
            "map_name": ""
        }
        # registra gli handler nel costruttore
        self.sio.on("connect",      self._on_connect)
        self.sio.on("joined_lobby", self._on_joined_lobby)
        self.sio.on("player_join",self._on_player_join)
        self.sio.on("player_left",  self._on_player_left)
        self.sio.on("update",  self._on_update)

    def _on_connect(self):
        print(f"Connesso al server, id: {self.sio.sid}")
        self.state["my_id"] = self.sio.sid

    def _on_joined_lobby(self, data):
        print(f"Entrato nella lobby: {data['lobbyId']}")
        self.state["lobby_id"] = data["lobbyId"]
        self.state["players"] = data["players"]
        self.state["my_id"] = data["myId"]
        self.state["map_name"] = data["mapName"]

    def _on_player_join(self, data):
        print(f"Nuovo giocatore: {data['playerId']}")
        self.state["players"] = data["players"]

    def _on_player_left(self, data):
        print(f"Giocatore uscito: {data['playerId']}")
        self.state["players"] = data["players"]
    
    def _on_update(self, player):
        # print(self.state["players"][player["id"]])
        self.state["players"][player["id"]]["car"] = player["car"]

    def get_lobby(self):
        return self.state["lobby_id"]

    def get_players(self):
        return self.state["players"]

    def get_id(self):
        return self.state["my_id"]

    def get_map(self):
        return self.state["map_name"]

    def open_connection(self):
        try:
            self.sio.connect(self.SERVER_URL)
            return False
        except Exception as e:
            return f"Errore di connessione: {e}"

    def disconnect(self):
        self.sio.disconnect()
    
    def send(self, r):
        if self.sio.connected:
            self.sio.emit("r", r)
