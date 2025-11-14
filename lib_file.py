import lib_gui as gui

import tkinter as tk
from tkinter import ttk
from matplotlib import pyplot as plt
import numpy as np
from PIL import Image, ImageTk # pour inserer une image
import os
import pickle as pk
import time

class Wmanager_file(gui.GraphicAverage):
    def file_save_rates(self):
        with open("notes.save", "wb") as file:
            file_manager = pk.Pickler(file)
            file_manager.dump(self.dict_ress)
    
    def file_load_rates(self):
        with open("notes.save", "rb") as file:
            file_manager = pk.Unpickler(file)
            self.dict_ress = file_manager.load()
            
    def caclul(self):
        self.save_entries()
        self.averages_display()
            
    def load(self):
        self.file_load_rates()
        self.averages_display()
        
    def save(self):
        self.save_entries()
        self.file_save_rates()
    
    def launch_gui(self):
        i = 0
        ress = list(self.dict_ress.keys())
        print(f"taille : {len(ress)}\n{ress}")
        for i, elt in enumerate(ress):
            print(elt)
            self.add_label(i, 2, 2, 2, elt)
            self.add_entry(i, 3, 2, 2, elt)
        self.add_button_command(0, 5, 5, 5, self.averages_display, "Valider")
        self.add_button_command(1, 5, 5, 5, self.load, "charger par fichier")
        self.add_button_command(2, 5, 5, 5, self.save, "sauvegarder les notes")
        self.launch(1200, 600)
        
coef_map_ue1 = {
    "R101" : 10,
    "R102" : 10,
    "R103" : 7,
    "R104" : 7,
    "R106" : 5,
    "R108" : 6,
    "R110" : 5,
    "R111" : 4,
    "R112" : 2,
    "R113" : 5,
    "R114" : 5,
    "SAE11" : 20,
    "SAE12" : 20,
    "SAE16" : 20
}

coef_map_ue2 = {
    "R101" : 4,
    "R103" : 2,
    "R104" : 8,
    "R105" : 6,
    "R110" : 5,
    "R111" : 5,
    "R112" : 2,
    "R113" : 9,
    "R114" : 9,
    "R115" : 3,
    "SAE13" : 29,
    "SAE16" : 7
}

coef_map_ue3 = {
    "R101" : 4,
    "R103" : 2,
    "R106" : 5,
    "R107" : 15,
    "R108" : 6,
    "R109" : 4,
    "R110" : 5,
    "R111" : 5,
    "R112" : 2,
    "R115" : 3,
    "SAE14" : 20,
    "SAE15" : 20,
    "SAE16" : 7
}

coef_list = [coef_map_ue1, coef_map_ue2, coef_map_ue3]

obj = GraphicAverage(coef_list)
obj.launch_gui()