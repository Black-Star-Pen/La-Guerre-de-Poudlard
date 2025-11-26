"""
Programme principal : La Guerre de Poudlard
Simulation d'un combat entre un Magicien Blanc et un Roi Sorcier.
"""

from app.magicien import Magicien
from app.roisorcier import RoiSorcier
from app.combat import Combat

def main() -> None:
    """
    Point d'entrée du programme.
    Crée les deux personnages et lance le combat.
    """
    # Création des deux combattants
    magicien = Magicien("Gandalf le Blanc")
    roi_sorcier = RoiSorcier("Le Roi-Sorcier d'Angmar")
    
    # Création et lancement du combat
    combat = Combat(magicien, roi_sorcier)
    combat.lancer_combat()

# Lancement du programme
if __name__ == "__main__":
    main()