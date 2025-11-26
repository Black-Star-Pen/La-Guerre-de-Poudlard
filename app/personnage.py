from abc import ABC, abstractmethod

class Personnage(ABC):
    """
    Classe abstraite représentant un personnage du combat.
    Ne peut pas être instanciée directement.
    """
    
    def __init__(self, nom: str):
        self._nom: str = nom
        self._vie: int = 100
        self._frappes: dict[str, tuple[int, int]] = {}  # nom_frappe -> (force, xp_gagnée)
        self._experience: int = 0
        self._degats: int = 0
        self.tour: str = ""  # ("joueur1" ou "joueur2")
    
    # Getters et Setters avec @property
    
    @property
    def nom(self) -> str:
        return self._nom
    
    @nom.setter
    def nom(self, valeur: str) -> None:
        if not isinstance(valeur, str) or len(valeur) == 0:
            raise ValueError("Le nom doit être une chaîne non vide")
        self._nom = valeur
    
    @property
    def vie(self) -> int:
        return self._vie
    
    @vie.setter
    def vie(self, valeur: int) -> None:
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("La vie doit être un entier positif")
        self._vie = valeur
    
    @property
    def frappes(self) -> dict[str, tuple[int, int]]:
        return self._frappes
    
    @frappes.setter
    def frappes(self, valeur: dict[str, tuple[int, int]]) -> None:
        if not isinstance(valeur, dict):
            raise ValueError("Les frappes doivent être un dictionnaire")
        self._frappes = valeur
    
    @property
    def experience(self) -> int:
        return self._experience
    
    @experience.setter
    def experience(self, valeur: int) -> None:
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("L'expérience doit être un entier positif")
        self._experience = valeur
    
    @property
    def degats(self) -> int:
        return self._degats
    
    @degats.setter
    def degats(self, valeur: int) -> None:
        if not isinstance(valeur, int) or valeur < 0:
            raise ValueError("Les dégâts doivent être un entier positif")
        self._degats = valeur
    
    # Méthodes abstraites (à implémenter dans les classes filles)
    
    @abstractmethod
    def frappe(self, cible: 'Personnage', nom_frappe: str) -> None:
        """Effectue une frappe sur la cible"""
        pass
    
    @abstractmethod
    def esquive(self) -> bool:
        """Tente d'esquiver une attaque"""
        pass
    
    @abstractmethod
    def recoit_degat(self, adversaire: 'Personnage', force: int) -> None:
        """Reçoit des dégâts de l'adversaire"""
        pass