from matplotlib import pyplot as plt # Utilise pour afficher graphiquement
import numpy as np # Utilisation pour les calculs mathematique

def average(coef_dict, rate_dict):
    """
        IN : coef_dict : cle = ressource
                        valeur = coefficient
            rate_dict : cle = ressource
                        valeur = note
        OUT : result : moyenne d'une UE

        Cette fonction calcul la moyenne pour une UE donnee, il faut être sur au prealable que
        les ressources concernes par une UE sont les memes que pour les moyennes de note pour toutes les
        ressouces (voir le assert)
    """

    assert type(coef_dict) == dict and type(rate_dict) == dict, "Les arguments doivent etre des dictionnaires python ! "
    assert list(coef_dict.keys()).sort() == list(rate_dict.keys()).sort(), "Les notes ne concerne pas l'UE renseigne ! Veuillez entrer le bon dictionnaire de coeficient"
    
    #List ordonnee des ressources
    ress_list:list = sorted(list(coef_dict.keys()))
    
    # Creation de la list pour le parcours de chaque ressources parmis les notes
    rate = []
    for ress in ress_list:
        rate.append(rate_dict[ress])

    # Creation de la list pour le parcours de chaque ressources parmis les coefficients
    coef = []
    for ress in ress_list:
        coef.append(coef_dict[ress])

    #renvoie du resultat de la moyenne des moyennes, avec les coefficients
    result = np.average(rate, weights = coef)
    return result

def avg_to_list(avg1, avg2, avg3):
    """
        IN : avg1 : moyenne 1
            avg2 : moyenne 2
            avg3 : moyenne 3

        OUT list : les trois moyennes combinees

        Met simplement les trois moyennes d'UE dans une list qui est retournee
    """
    return [avg1, avg2, avg3]

def columns_color(avg_list):
    """
        IN : avg_list : list des moyennes des UE
        OUT : result : list des couleur associees

        Cette fonction calcul la couleur en fonction de la moyenne d'une UE

    """

    for avg in avg_list:
        assert avg >= 0 and avg <= 20, "Valeur de la moyenne erronee ! Soyez sur que les moyennes se situent entre 0 et 20"

    result = []

    for avg in avg_list:
        if avg >= 10:
            result.append('tab:green') # retourne g pour le vert (green)
        elif avg >= 8:
            result.append('tab:orange') # retourne o pour le orange (orange)
        else:
            result.append('tab:red') # retourne r pour le rouge (red)

    return result

def bar_chart_semester(avg_list, semester):
    """IN : avg_list(list) : List des moyennes d'UE
            semester(int)
    
        Cette procedure affiche un diagramme a bar colores des resultats en fonction des moyennes d'UE
    """
    assert type(avg_list) == list and len(avg_list) == 3, "Votre argument n'est pas une list de trois moyennes"
    assert semester == 1 or semester == 2, "semester doit etre egal a un ou deux"

    fig, ax = plt.subplots() # extraction des references vers les objets
    
    bar_name = ['UE 1', 'UE 2', 'UE 3'] # nom de chaque bar 
    bar_labels = ['UE valide', 'UE en suspend', 'UE invalide'] # Les differentes possibilites d'etat des UE
    bar_colors = columns_color(avg_list) # couleur des bar selon leur etat
    
    ax.bar(bar_name, avg_list, label=bar_labels, color=bar_colors) # entree des valeurs dans l'objet des bars

    plt.ylim(bottom = 0, top = 20)
    ax.set_ylabel('Moyenne de l\'UE') # mise en place du nom pour l'axe y
    ax.set_title(f'Diagramme des moyennes d\'UE pour le semestre {semester}') # Mise en place du titre du diagramme
    ax.legend(title = 'Etat d\'une UE') # Legende pour les couleurs
    
    plt.show()
    
# Dictionaires de test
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

rate_map_ue1 = {
    "R101" : 9,
    "R102" : 10,
    "R103" : 11,
    "R104" : 12,
    "R106" : 13,
    "R108" : 14,
    "R110" : 15,
    "R111" : 16,
    "R112" : 17,
    "R113" : 18,
    "R114" : 19,
    "SAE11" : 11,
    "SAE12" : 11,
    "SAE16" : 11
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

rate_map_ue2 = {
    "R101" : 9,
    "R103" : 9,
    "R104" : 9,
    "R105" : 9,
    "R110" : 9,
    "R111" : 9,
    "R112" : 9,
    "R113" : 9,
    "R114" : 9,
    "R115" : 9,
    "SAE13" : 9,
    "SAE16" : 9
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

rate_map_ue3 = {
    "R101" : 5,
    "R103" : 2,
    "R106" : 5,
    "R107" : 1,
    "R108" : 6,
    "R109" : 4,
    "R110" : 5,
    "R111" : 5,
    "R112" : 2,
    "R115" : 3,
    "SAE14" : 2,
    "SAE15" : 11,
    "SAE16" : 7
}

#test de avg

avg1 = average(coef_map_ue1, rate_map_ue1)
avg2 = average(coef_map_ue2, rate_map_ue2)
avg3 = average(coef_map_ue3, rate_map_ue3)

print(f"resultat UE1 : {avg1}")
print(f"resultat UE2 : {avg2}")
print(f"resultat UE3 : {avg3}")

#test de avg_to_list

avg_list = avg_to_list(avg1, avg2, avg3)

print(f"resultat des list : {avg_list}")

#test de columns_color

print(f"resultats des couleurs : {columns_color(avg_list)}")

#test de bar_chart_semester

print(f"resultats de l'affichage graphique : {bar_chart_semester(avg_list, 1)}")