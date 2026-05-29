# 🎮 Car Game

Un progetto di gioco multiplayer basato su architettura client-server con comunicazione real-time tramite WebSocket.

![License](https://img.shields.io/badge/license-ISC-blue.svg)
![Node.js](https://img.shields.io/badge/Node.js-v18%2B-green.svg)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)

## 📋 Descrizione

**Car Game** è un progetto di gioco multiplayer che sfrutta una moderna architettura client-server per offrire un'esperienza di gioco fluida e reattiva. 

- **Client**: Sviluppato in **Python** con logica di gameplay locale
- **Server**: Sviluppato in **Node.js** con Socket.IO per gestione real-time
- **Comunicazione**: **WebSocket** bidirezionale per sincronizzazione istantanea
- **Networking**: Integrazione **ngrok** per testing e sviluppo

## 🏗️ Architettura

### Struttura ad Alto Livello

```
Car Game
├── Client (Python)
│   ├── Interfaccia di gioco
│   ├── Logica locale
│   └── Comunicazione WebSocket
│
└── Server (Node.js)
    ├── Game Engine
    ├── Gestione Lobbies
    ├── Sincronizzazione stato
    └── WebSocket Handler
```

### Stack Tecnologico

| Componente | Tecnologia | Versione |
|-----------|-----------|---------|
| **Server** | Node.js | v18+ |
| **Comunicazione** | Socket.IO | ^4.8.3 |
| **Tunneling** | ngrok | ^1.7.0 |
| **Client** | Python | 3.8+ |
| **VCS** | Git | - |

## 📁 Struttura del Progetto

### Client (Python)

```
client/
├── main.py                 # Punto di ingresso
├── src/
│   ├── __init__.py
│   ├── app.py             # Applicazione principale
│   ├── core/              # Logica core
│   │   └── MainLoop       # Loop principale del gioco
│   ├── gameplay/          # Meccaniche di gioco
│   ├── services/          # Servizi e connettività
│   └── utils/             # Funzioni di utilità
└── assets/                # Risorse (sprite, mappe, etc)
```

### Server (Node.js)

```
server/
├── main.js                # Punto di ingresso
├── package.json           # Dipendenze
├── src/
│   ├── app.js            # Applicazione principale
│   ├── core/
│   │   └── engine.js     # Motore di gioco server-side
│   ├── models/
│   │   └── lobby.js      # Modello lobby
│   ├── managers/
│   │   └── lobbies_manager.js  # Gestione lobbies
│   ├── services/
│   │   └── socket.js     # Handler WebSocket
│   └── utils/
│       └── maps.js       # Gestione mappe
└── node_modules/         # Dipendenze
```

## 🚀 Installazione

### Prerequisiti

- **Node.js** v18 o superiore
- **Python** 3.8 o superiore
- **npm** (incluso con Node.js)

### Setup Server (Node.js)

```bash
# Navigare nella directory server
cd server

# Installare le dipendenze
npm install

# Avviare il server
npm start
```

### Setup Client (Python)

```bash
# Navigare nella directory client
cd client

# (Opzionale) Creare un virtual environment
python -m venv venv
source venv/bin/activate  # Su Windows: venv\Scripts\activate

# Installare le dipendenze (se presente requirements.txt)
pip install -r requirements.txt

# Avviare il client
python main.py
```

## 📦 Dipendenze

### Server

```json
{
  "socket.io": "^4.8.3",      // Comunicazione WebSocket real-time
  "@ngrok/ngrok": "^1.7.0"    // Tunneling per esposizione server
}
```

### Client

Le dipendenze Python possono essere gestite tramite `requirements.txt`:

```bash
pip install -r requirements.txt
```

## ⚡ Caratteristiche

- ✅ **Multiplayer Real-time** - Comunicazione istantanea tra giocatori
- ✅ **WebSocket** - Protocollo bidirezionale per bassa latenza
- ✅ **Sistema di Lobbies** - Organizzazione di partite multiplayer
- ✅ **Game Engine** - Motore di gioco server-side per sincronizzazione
- ✅ **Gestione Mappe** - Sistema per caricare e gestire mappe di gioco
- ✅ **Modulare** - Separazione chiara tra componenti (core, gameplay, services)
- ✅ **Tunneling Network** - Integrazione ngrok per testing pubblico

## 🎯 Flusso di Gioco

```
1. INIZIALIZZAZIONE
   └─> Client avvia MainLoop
   └─> Client si connette al server

2. CONNESSIONE
   └─> Server riceve connessione WebSocket
   └─> Socket.IO istanzia un nuovo client

3. LOBBY
   └─> Giocatore entra in una lobby
   └─> LobbyManager organizza i giocatori

4. GAMEPLAY
   └─> Game Engine inzia la partita
   └─> Client e Server sincronizzano lo stato

5. SINCRONIZZAZIONE
   └─> Scambio real-time di messaggi via WebSocket
   └─> Aggiornamenti stato di gioco

6. TERMINE
   └─> Fine della partita
   └─> Ritorno alla lobby
```

## 💻 API / Events

### WebSocket Events (Socket.IO)

Gli eventi WebSocket sono scambiati tra client e server per coordinare il gameplay. Esempi tipici:

```javascript
// Client -> Server
socket.emit('player:join-lobby', { lobbyId, playerId });
socket.emit('game:move', { direction, speed });
socket.emit('game:action', { actionType, params });

// Server -> Client
socket.on('game:state-update', (gameState) => {});
socket.on('player:joined', (player) => {});
socket.on('game:end', (result) => {});
```

## 🛠️ Sviluppo

### Eseguire in Sviluppo

**Terminal 1 - Server:**
```bash
cd server
npm install
npm start
```

**Terminal 2 - Client:**
```bash
cd client
python main.py
```

### Debug

Per abilitare log di debug, usare variabili d'ambiente:

```bash
# Su Unix/Linux/Mac
DEBUG=* npm start

# Su Windows
set DEBUG=* && npm start
```

## 🌐 Deployment

### Sviluppo (con ngrok)

Il server è configurato per usare ngrok, permettendo di esporre il server localmente in modo pubblico:

```bash
cd server
npm start
# ngrok creerà un URL pubblico automaticamente
```

### Produzione

Per produzione, si consiglia:

1. **Hosting**: AWS, Heroku, DigitalOcean, Railway, etc.
2. **Database**: MongoDB, PostgreSQL per persistenza dati
3. **Socket.IO Adapter**: Redis adapter per supportare multiple istanze server
4. **CDN**: Per asset statici (sprite, mappe, etc.)
5. **Monitoring**: ELK stack, Datadog, New Relic

**Esempio deployment Heroku:**

```bash
# Creare Procfile nella root
echo "web: cd server && npm start" > Procfile

# Deploy
git push heroku main
```

## 🧪 Testing

```bash
# Server (da implementare)
cd server
npm test

# Client (da implementare)
cd client
pytest
```

## 📚 Documentazione

- **Architettura**: Vedere `docs/architecture.md`
- **API WebSocket**: Vedere `docs/websocket-api.md`
- **Setup**: Consultare le sezioni "Installazione" e "Sviluppo" di questo README

## 🤝 Contribuire

Le contribuzioni sono benvenute! Per contribuire:

1. Fork il repository
2. Crea un branch (`git checkout -b feature/my-feature`)
3. Commit i cambiamenti (`git commit -m 'Add my feature'`)
4. Push al branch (`git push origin feature/my-feature`)
5. Apri una Pull Request

## ⚙️ Configurazione

### Variabili d'Ambiente (Server)

```bash
PORT=3000                    # Porta server (default: 3000)
NGROK_AUTHTOKEN=your_token  # Token ngrok (opzionale)
DEBUG=socket.io:*           # Debug logging
```

### Variabili d'Ambiente (Client)

```bash
SERVER_URL=http://localhost:3000  # URL server
DEBUG=1                            # Debug logging
```

## 📝 License

ISC License - vedi il file LICENSE per dettagli.

## 👤 Autore

**SciarriniAlessandro**

- GitHub: [@SciarriniAlessandro](https://github.com/SciarriniAlessandro)

## 🙋 Support

Per dubbi o problemi:

1. Controlla le [Issues](https://github.com/SciarriniAlessandro/car-game/issues) esistenti
2. Crea una nuova Issue con descrizione dettagliata
3. Includi logs e steps per riprodurre il problema

## 📌 Roadmap

- [ ] Implementare autenticazione giocatori
- [ ] Aggiungere sistema di punteggi persistente
- [ ] Creare multiple mappe di gioco
- [ ] Implementare power-ups e bonus
- [ ] Aggiungere chat in-game
- [ ] Supportare party multiplayer avanzate
- [ ] Aggiungere analytics e telemetria
- [ ] Implementare mobile client (web)
- [ ] Aggiungere replay system
- [ ] Supportare ranked matchmaking

## 🔗 Link Utili

- [Socket.IO Documentation](https://socket.io/docs/)
- [ngrok Documentation](https://ngrok.com/docs)
- [Node.js Documentation](https://nodejs.org/en/docs/)
- [Python Documentation](https://docs.python.org/)

---

**Generato**: 2026-05-29  
**Repository**: [SciarriniAlessandro/car-game](https://github.com/SciarriniAlessandro/car-game)  
**Branch**: agents-generazione-pdf-scheda-progetto
