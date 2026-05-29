const maps = [
    { "name": "test" }
];

export function random_map() {
    return maps[Math.floor(Math.random() * maps.length)];
}

export function add_map(map) {
    const index = maps.indexOf(map);
    if (index > -1) {
        return 0;
    } else {
        maps.push(map);
        return 1;
    }
}
export function remove_map(map) {
    const index = maps.indexOf(map);
    if (index > -1) {
        maps.splice(index, 1);
        return 1;
    } else {
        return 0;
    }
}