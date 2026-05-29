export function update_car(car, dt) {
    let params = car["params"];
    let diff_v = params["speed_target"] - car["speed"];
    let step_v = params["accel"] * dt;
    if (Math.abs(diff_v) < step_v) {
        car["speed"] = params["speed_target"];
    } else {
        car["speed"] += step_v * ((diff_v > 0)? 1 : -1);
    }

    // aggiorna sterzo
    let steer_target = params["steer_target"];
    if (params["auto_steer"] && Math.abs(car["speed"]) > 5 && steer_target === 0) {
        steer_target = 0.0;
    }
    let diff_s = steer_target - car["steer"];
    let step_s = params["steer_speed"] * dt;
    if (Math.abs(diff_s) < step_s) {
        car["steer"] = steer_target;
    } else {
        car["steer"] += step_s * ((diff_s > 0)? 1 : -1);
    }

    // aggiorna posizione e angolo
    let speed = car["speed"];
    let steer = car["steer"];
    let angle = car["angle"];

    if (Math.abs(speed) > 0.01) {
        const a_rad = angle*Math.PI/180;
        car["x"] += Math.cos(a_rad) * speed * dt;
        car["y"] += Math.sin(a_rad) * speed * dt;
        if (Math.abs(steer) > 0.1) {
            const r = car["passo"] / Math.tan(steer*Math.PI/180);
            car["angle"] += ((speed * dt) / r)*180/Math.PI;
        }
    }
}