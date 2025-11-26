# app/combat/combat.py

import random
from app.display import Display
from app.personnage import Personnage


class Combat:

    def __init__(self, joueur1: Personnage, joueur2: Personnage):
        self.joueur1 = joueur1
        self.joueur2 = joueur2
        self.tour_numero = 0

    def lancer_combat(self):

        Display.intro_combat()

        while self.joueur1.degats < self.joueur1.vie and self.joueur2.degats < self.joueur2.vie:

            self.tour_numero += 1
            Display.afficher_tour(self.tour_numero)

            # --- Tour joueur 1 ---
            Display.afficher_frappe(self.joueur1.nom)
            frappe_j1 = random.choice(list(self.joueur1.frappes.keys()))
            self.joueur1.frappe(self.joueur2, frappe_j1)
            Display.afficher_stats(self.joueur2)

            if self.joueur2.degats >= self.joueur2.vie:
                break

            Display.afficher_separation()

            # --- Tour joueur 2 ---
            Display.afficher_frappe(self.joueur2.nom)
            frappe_j2 = random.choice(list(self.joueur2.frappes.keys()))
            self.joueur2.frappe(self.joueur1, frappe_j2)
            Display.afficher_stats(self.joueur1)

            if self.joueur1.degats >= self.joueur1.vie:
                break

            Display.afficher_separation()

        self.annoncer_vainqueur()

    def annoncer_vainqueur(self):

        Display.fin_combat()

        if self.joueur1.degats >= self.joueur1.vie:
            Display.afficher_vainqueur(self.joueur2.nom, self.joueur2.experience)
        else:
            Display.afficher_vainqueur(self.joueur1.nom, self.joueur1.experience)
