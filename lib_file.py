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