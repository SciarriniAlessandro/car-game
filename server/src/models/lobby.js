import { random_map } from "./../utils/maps.js";
const TAGS = [
    "speed",
    "wins",
    "wins-strick",
    "looses",
    "kills",
    "kills-strick"
]
export class Lobby {
    constructor(id) {
        this.MAX_LOBBY_SLOTS = 4;
        this.id = id;
        this.map = random_map();
        this.users = {};
    }
    get_users() {
        return this.users;
    }
    get_user(id) {
        if (this.users[id] === undefined) {
            return 0;
        }
        return this.users[id];
    }
    add_user(id) {
        if (Object.keys(this.users).length === 4) {
            return 0;
        }
        if (this.users[id] !== undefined) {
            return 0;
        }
        this.users[id] = {
            "id": id,
            "car": {
                "x": 0, 
                "y": 0,
                "angle": 90.0,
                "speed": 0.0,
                "steer": 0.,
                "params": {
                    "speed_target": 0.0,
                    "steer_target": 0.0,
                    "accel": 80.0,
                    "steer_speed": 60.0,
                    "auto_steer": true
                },
                "passo": 60,
                "carreggiata": 30
            },
            "best-speed": null,
            "wins": 0,
            "wins-strick": 0,
            "looses": 0,
            "kills": 0,
            "kills-strick": 0,
        };
        return 1;
    }
    
    remove_user(id) {
        if (this.users[id] === undefined) {
            return 0;
        }
        delete this.users[id];
        return 1;
    }
    
    update_score(id, tag, score) {
        if (this.users[id] === undefined) {
            return 0;
        }
        if (!TAGS.includes(tag)) {
            return 0;
        }
        // if (score accettable)
        this.users[id][tag] = score;
        return 1;
    }

}