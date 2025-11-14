import tkinter as tk
from tkinter import ttk
from matplotlib import pyplot as plt
import numpy as np
from PIL import Image, ImageTk # poue inserer une image

class Wmanager:
    def __init__(self):
        self.win = tk.Tk()
        self.queue = []
        self.operation = []
        self.entry_val = []
        self.images = []  # pour éviter que les images soient détruites
        print("OBJET CREE")

    def get_window(self):
        return self.win

    def add_frame(self):
        frame = ttk.Frame(self.win)
        frame.grid()

    def add_label(self, x, y, pad_x, pad_y, txt="default"):
        michel = ttk.Label(self.win, text=txt)
        self.queue.append([michel, x, y, pad_x, pad_y])

    def add_button(self, x, y, pad_x, pad_y, txt="default"):
        button = ttk.Button(self.win, text=txt)
        self.queue.append([button, x, y, pad_x, pad_y])

    def add_button_command(self, x, y, pad_x, pad_y, func, txt="default"):
        button = ttk.Button(self.win, text=txt, command=func)
        self.queue.append([button, x, y, pad_x, pad_y])

    def add_image(self, x, y, pad_x, pad_y, file_name, anchor):
        img = Image.open(file_name)
        img = img.resize((300, 200))
        pict = ImageTk.PhotoImage(img)
        canvas = tk.Canvas(self.win, width=300, height=200)
        self.queue.append([canvas, x, y, pad_x, pad_y, pict, anchor])
        self.images.append(pict)  # garde une référence

    def operation_init(self, x, y, pad_x, pad_y, txt):
        self.operation = [x, y, pad_x, pad_y, txt]

    def launch(self, width, height):
        self.win.geometry(f"{width}x{height}")
        self.add_frame()
        for temp in list(self.queue):
            temp[0].grid(row=temp[1], column=temp[2], padx=temp[3], pady=temp[4])
            if isinstance(temp[0], tk.Canvas):
                temp[0].create_image(0, 0, image=temp[5], anchor=temp[6])
        self.queue.clear()
        self.win.mainloop()

class GraphicAverage(Wmanager):
    def __init__(self, list_dict_coeff):
        Wmanager.__init__(self)
        self.dict_coeff = list_dict_coeff
        self.dict_ress = {
            "R101" : 0,
            "R102" : 0,
            "R103" : 0,
            "R104" : 0,
            "R105" : 0,
            "R106" : 0,
            "R107" : 0,
            "R108" : 0,
            "R109" : 0,
            "R110" : 0,
            "R111" : 0,
            "R112" : 0,
            "R113" : 0,
            "R114" : 0,
            "R115" : 0,
            "SAE11" : 0,
            "SAE12" : 0,
            "SAE13" : 0,
            "SAE14" : 0,
            "SAE15" : 0,
            "SAE16" : 0
        }
        self.entry_widgets = {}
        self.averages = []

    def save_entries(self):
        ress_name = list(self.dict_ress.keys())
        for elt in ress_name:
            self.dict_ress[elt] = float(self.entry_widgets[elt].get())

    def columns_color(self):
        result = []

        for avg in self.averages:
            if avg >= 10:
                result.append('green') # retourne g pour le vert (green)
            elif avg >= 8:
                result.append('orange') # retourne o pour le orange (orange)
            else:
                result.append('red') # retourne r pour le rouge (red)
        return result
    
    def graph_display(self):
        fig, ax = plt.subplots() # extraction des references vers les objets
    
        bar_name = ['UE 1', 'UE 2', 'UE 3'] # nom de chaque bar 
        bar_labels = ['UE valide', 'UE en suspend', 'UE invalide'] # Les differentes possibilites d'etat des UE
        bar_colors = self.columns_color() # couleur des bar selon leur etat
        
        ax.bar(bar_name, self.averages, label=bar_labels, color=bar_colors) # entree des valeurs dans l'objet des bars
    
        plt.ylim(bottom = 0, top = 20)
        ax.set_ylabel('Moyenne de l\'UE') # mise en place du nom pour l'axe y
        ax.set_title(f'Diagramme des moyennes d\'UE pour ce semestre') # Mise en place du titre du diagramme
        ax.legend(title = 'Etat d\'une UE') # Legende pour les couleurs

        plt.savefig("diagramme.png")
        
        img = Image.open("diagramme.png")
        img = img.resize((640, 480))
        pict = ImageTk.PhotoImage(img)
        self.images.append(pict)
        
        canvas = tk.Canvas(self.win, width=640, height=480)
        canvas.grid(column=6, row=1, padx=2, pady=2)
        canvas.create_image(0, 0, image=pict, anchor="nw")

    def calc_average(self):
        self.save_entries()
        self.averages.clear()
        for coeff in self.dict_coeff:
            ress_list = list(coeff.keys())
            coeff_list = list(coeff.values())
            rate_list = [self.dict_ress[r] for r in ress_list]
            self.averages.append(np.average(rate_list, weights=coeff_list))
        
    def averages_display(self):
        print("Affichage des moyennes")
        self.calc_average()
        self.graph_display()
        label = ttk.Label(self.win, text=f"Moyennes :\n- UE1 {self.averages[0]}\n- UE2 {self.averages[1]}\n- UE3 {self.averages[2]}")
        label.grid( column = 6, row=0, padx= 2, pady= 2)
            
    def add_entry(self, x, y, pad_x, pad_y, key):
        data = ttk.Entry(self.win)
        datalist = [data, x, y, pad_x, pad_y]
        self.entry_widgets[key] = data
        self.queue.append(datalist)
    
    def launch_gui(self):
        i = 0
        ress = list(self.dict_ress.keys())
        print(f"taille : {len(ress)}\n{ress}")
        for i, elt in enumerate(ress):
            print(elt)
            self.add_label(i, 2, 2, 2, elt)
            self.add_entry(i, 3, 2, 2, elt)
        self.add_button_command(0, 5, 5, 5, self.averages_display, "Valider")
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