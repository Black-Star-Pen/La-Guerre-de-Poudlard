import random
from app.personnage import Personnage

class Magicien(Personnage):
    """
    Classe représentant un Magicien Blanc.
    Hérite de la classe abstraite Personnage.
    """
    
    def __init__(self, nom: str):
        super().__init__(nom)
        # Définition des frappes : nom -> (force, xp_gagnée)
        self._frappes = {
            "Boule de tes Morts": (15, 5),    # Frappe super légère, mais qui fait mal quand même
            "Éclair de ta Soeur": (25, 12)         # Frappe Ultra power puissante de fou malade
        }
    
    def frappe(self, cible: Personnage, nom_frappe: str) -> None:
        """
        Effectue une frappe sur la cible.
        Si la cible esquive, aucun dégât n'est infligé.
        """
        if nom_frappe not in self._frappes:
            print(f"❌ Frappe '{nom_frappe}' inconnue !")
            return
        
        force, xp = self._frappes[nom_frappe]
        
        # Affichage de l'attaque
        print(f"\033[94m🪄  {self._nom} lance {nom_frappe} !\033[0m")
        
        # Vérifier si la cible esquive
        if cible.esquive():
            print(f"\033[93m✨ {cible.nom} esquive l'attaque !\033[0m")
        else:
            # Inflige les dégâts et gagne de l'expérience
            cible.recoit_degat(self, force)
            self._experience += xp
            print(f"\033[91m💥 Touché ! {force} points de dégâts infligés !\033[0m")
    
    def esquive(self) -> bool:
        """
        Tente d'esquiver une attaque.
        20% de chance d'esquiver.
        """
        return random.random() < 0.20
    
    def recoit_degat(self, adversaire: Personnage, force: int) -> None:
        """
        Reçoit des dégâts.
        Les dégâts totaux = force + expérience de l'adversaire.
        """
        degats_totaux = force + adversaire.experience
        self._degats += degats_totaux