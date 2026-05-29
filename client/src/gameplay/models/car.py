import gc
import os
import pygame
from pygame import image
from pygame.transform import rotate, smoothscale

class Car:
    def __init__(self, scale_factor: float = 0.2):
        # Disabilitiamo il Garbage Collector durante l'allocazione massiva di superfici
        gc.disable()
        self.layers = {}
        self.path = "./assets/car"
        
        # Inizializziamo Pygame in modalità nascosta se non è già stato fatto
        if not pygame.display.get_init():
            pygame.init()
            pygame.display.set_mode((1, 1), pygame.HIDDEN)
        
        # 1. Troviamo e ordiniamo tutti i file dei layer
        self._file_car = sorted(os.listdir(self.path))
        self._totale_layer = len(self._file_car)

        # 2. Caricamento e ridimensionamento sincrono iniziale
        for file_name in self._file_car:
            layer_idx = int(file_name.split("_")[1].split(".")[0])
            self.layers[layer_idx] = {}
            
            full_path = os.path.join(self.path, file_name)
            img_originale = image.load(full_path).convert_alpha()
            
            w_orig, h_orig = img_originale.get_size()
            nuovo_w = int(w_orig * scale_factor)
            nuovo_h = int(h_orig * scale_factor)
            
            img_base = smoothscale(img_originale, (nuovo_w, nuovo_h))
            
            # Popoliamo la tabella di lookup a step di 3 gradi
            for angolo in range(0, 360, 3):
                if list(self.layers[layer_idx].keys()) == []:
                     self.layers[layer_idx][0] = img_base
                
                if angolo != 0:
                    self.layers[layer_idx][angolo] = rotate(img_base, -angolo)

    def get_closest_angle(self, angolo: float) -> int:
        angolo_periodico = angolo % 360
        multiplo_vicino = round(angolo_periodico / 3) * 3
        if multiplo_vicino == 360:
            return 0
        return multiplo_vicino

    def delete(self):
        gc.enable()
        gc.collect()