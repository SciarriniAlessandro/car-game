from src.core.abstracts import Scene
from src.services import Socket
from src.utils import colors
from src.gameplay.models.car import Car

from pygame import Surface
from pygame.math import Vector2
import math
import sys

class Game(Scene):
    
    def __init__(self, renderer):
        super().__init__(renderer)
        self.sio = Socket()
        self.surface = Surface(self.renderer.size())
        
        # Inizializziamo l'auto con il fattore di scala desiderato
        self.scale_factor = 0.2
        self.car = Car(scale_factor=self.scale_factor)
        
        # PIVOT ORIGINALE (sull'asse posteriore dell'immagine non scalata)
        self.BASE_PIVOT_X = 392
        self.BASE_PIVOT_Y = 256
        
        # Distanza compattata tra i layer per eliminare l'effetto fisarmonica
        self.STACK_OFFSET_Y = 0.4

        if e:=self.sio.open_connection():
            print(e)
            sys.exit(1)
    
    def draw_info(self, car):
        lines = [
            f"Posizione:   ({car['x']:.1f}, {car['y']:.1f})",
            f"Angolo:      {car['angle']:.1f}°",
            f"Velocità:    {car['speed']:.1f} px/s",
            f"Sterzo:      {car['steer']:.1f}°",
            f"",
            f"[W/S]  velocità target +/-",
            f"[A/D]  sterzo target +/-"
        ]
        for i, line in enumerate(lines):
            col = colors.YELLOW if i < 4 else colors.GRAY
            surf = self.renderer.font("Consolas", 16).render(line, True, col)
            self.surface.blit(surf, (20, 20 + i * 22))
    
    def get_car_points(self, car):
        size = self.renderer.size()
        x, y, angle = car["x"], car["y"], car["angle"]
        a = math.radians(angle)
        ax, ay = math.cos(a), math.sin(a)
        px, py = -ay, ax
        
        # Centro dello schermo come origine del sistema di riferimento
        cx, cy = size[0] / 2, size[1] / 2
        
        # FIX: Coordinate centrate a schermo coerenti per tutti i punti della vettura
        rear_mid  = (cx + x, cy - y)
        front_mid = (cx + (x + ax * car["passo"]), cy - (y + ay * car["passo"]))
        
        rear_l  = (cx + (x + px * car["carreggiata"]), cy - (y + py * car["carreggiata"]))
        rear_r  = (cx + (x - px * car["carreggiata"]), cy - (y - py * car["carreggiata"]))
        
        front_l = (front_mid[0] + px * car["carreggiata"], front_mid[1] + py * car["carreggiata"])
        front_r = (front_mid[0] - px * car["carreggiata"], front_mid[1] - py * car["carreggiata"])
        
        return rear_mid, front_mid, rear_l, rear_r, front_l, front_r

    def event_handler(self, e):
        self.sio.send(e)
    
    def update(self, dt):
        ctx = {
            "lobby": self.sio.get_lobby(),
            "players": self.sio.get_players(),
            "id": self.sio.get_id(),
            "map": self.sio.get_map()
        }
        
        self.surface.fill(colors.BG_COLOR)
        
        # Griglia
        WIDTH, HEIGHT = self.renderer.size()
        for gx in range(0, WIDTH, 60):
            self.renderer.line(self.surface, (25, 25, 40), (gx, 0), (gx, HEIGHT))
        for gy in range(0, HEIGHT, 60):
            self.renderer.line(self.surface, (25, 25, 40), (0, gy), (WIDTH, gy))
        
        str_title = ""
        if ctx["lobby"]:
            str_title = f"{ctx['lobby']}"
        if ctx["map"]:
            str_title += f" - {ctx['map']}"
        
        title = self.renderer.font("Consolas", 20).render(str_title, True, colors.CYAN)
        self.surface.blit(title, (WIDTH//2 - title.get_width()//2, 10))
        
        for i, player_id in enumerate(ctx["players"]):
            label = player_id
            c = colors.WHITE
            if player_id == ctx["id"]:
                label += " (tu)"
                c = colors.BLUE
            text = self.renderer.font(None, 28).render(label, True, colors.BLUE if player_id == ctx["id"] else colors.WHITE)
            self.surface.blit(text, (WIDTH - text.get_width() - 10, 80 + i * 25))
            
            car = ctx["players"][player_id]["car"]
            size = self.renderer.size()
            
            # Disegno componenti logiche di debug
            self.renderer.circle(self.surface, c, (size[0]/2+car["x"], size[1]/2-car["y"]), 5)
            self.draw_info(car)
            rear_mid, front_mid, rear_l, rear_r, front_l, front_r = self.get_car_points(car)
            self.renderer.line(self.surface, colors.GREEN, rear_mid, front_mid, 3)
            
            # =========================================================================
            # CORREZIONE SPRITE STACKING ANCORATO ALL'ASSE POSTERIORE
            # =========================================================================
            # Il punto sullo schermo dove si trova l'asse delle ruote posteriori (rear_mid)
            car_screen_x = size[0]/2 + car["x"]
            car_screen_y = size[1]/2 - car["y"]
            
            # Allineamento angolo: le immagini native guardano a sinistra (180°). 
            # Sincronizziamo la rotazione con il sistema di riferimento invertendo l'angolo.
            angolo_rendering = (180 - car["angle"]) % 360
            angolo_lookup = self.car.get_closest_angle(angolo_rendering)
            
            for layer_idx in sorted(self.car.layers.keys()):
                sprite_strato = self.car.layers[layer_idx][angolo_lookup]
                
                # Prendiamo le dimensioni del layer base (scalato) a 0 gradi
                w_scalato, h_scalato = self.car.layers[layer_idx][0].get_size()
                
                # Scaliamo i valori del pivot fisso in base al fattore di scala reale
                pivot_scalato_x = self.BASE_PIVOT_X * self.scale_factor
                pivot_scalato_y = self.BASE_PIVOT_Y * self.scale_factor
                
                # Calcoliamo il vettore di offset dal perno di rotazione (pivot) al centro geometrico
                # Invertendo i segni, lo vincoliamo stabilmente al retrotreno
                offset_centro = Vector2(w_scalato / 2 - pivot_scalato_x, h_scalato / 2 - pivot_scalato_y)
                
                # Ruotiamo il vettore di offset mantenendo la sincronia con l'orientamento delle immagini pre-ruotate
                offset_centro.rotate_ip(angolo_lookup)
                
                # Otteniamo le dimensioni della bounding box dinamica ruotata attuale
                spr_w, spr_h = sprite_strato.get_size()
                
                # Calcolo del punto esatto per l'operazione di blit
                blit_x = car_screen_x + offset_centro.x - (spr_w / 2)
                blit_y = car_screen_y + offset_centro.y - (spr_h / 2) - (layer_idx * self.STACK_OFFSET_Y)
                
                self.surface.blit(sprite_strato, (blit_x, blit_y))
            # =========================================================================
            
    def draw(self):
        self.renderer.blit(self.surface, (0, 0))
    
    def end(self):
        self.sio.disconnect()
        self.car.delete()