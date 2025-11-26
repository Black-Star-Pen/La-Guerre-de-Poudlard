# ⚔️ La Guerre de Poudlard

Simulation d'un combat épique entre un Magicien Blanc et un Roi Sorcier, inspiré de l'univers du Seigneur des Anneaux.

## 📋 Description

Ce projet est une simulation de combat automatique entre deux personnages :
- **Gandalf le Blanc** (Magicien) 🪄
- **Le Roi-Sorcier d'Angmar** (Roi Sorcier) ⚔️

Le combat se déroule en tours alternés jusqu'à ce qu'un personnage soit vaincu. Chaque personnage dispose de sorts uniques, peut esquiver des attaques et gagne de l'expérience au fil du combat.

## 🎯 Fonctionnalités

- ✅ Combat automatique (aucune interaction utilisateur)
- ✅ Système d'expérience et de dégâts
- ✅ Mécanisme d'esquive aléatoire
- ✅ Affichage coloré avec icônes Unicode
- ✅ Annonce du vainqueur à la fin

## 📂 Structure du projet

```
LaGuerreDePoudlard/
│
├── personnage.py          # Classe abstraite de base
├── magicien.py            # Classe Magicien
├── roisorcier.py          # Classe RoiSorcier
├── combat.py              # Logique du combat
├── display.py             # Affichage des messages
├── LaGuerreDePoudlard.py  # Fichier principal
└── README.md              # Ce fichier
```

## 🚀 Installation et exécution

### Prérequis
- Python 3.10 ou supérieur

### Lancer le programme

```bash
python LaGuerreDePoudlard.py
```

## 🎮 Règles du jeu

### Personnages

**Magicien Blanc** 🪄
- Boule de Lumière : 15 de dégâts, +5 XP
- Éclair Sacré : 25 de dégâts, +12 XP
- 20% de chance d'esquiver

**Roi Sorcier** ⚔️
- Ombre Glaciale : 18 de dégâts, +6 XP
- Malédiction Noire : 23 de dégâts, +11 XP
- 20% de chance d'esquiver

### Mécanique de combat

1. **Vie** : Chaque personnage commence avec 100 points de vie
2. **Dégâts** : Calculés selon la formule : `Force de frappe + Expérience de l'attaquant`
3. **Expérience** : Gagnée à chaque attaque réussie
4. **Victoire** : Le premier personnage dont les dégâts totaux dépassent 100 perd le combat

## 📊 Exemple de sortie

```
⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡
✨ DÉBUT DU COMBAT ✨
⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡

━━━ TOUR 1 ━━━

🎯 Tour de Gandalf le Blanc
🪄 Gandalf le Blanc lance Éclair de tes Morts !
💥 Touché ! 25 points de dégâts infligés !
  ❤️ Vie de Le Roi-Sorcier d'Angmar: 75/100
  ⭐ Expérience: 0

══════════════════════════════════════════════════════════════

🎯 Tour de Le Roi-Sorcier d'Angmar
⚔️ Le Roi-Sorcier d'Angmar utilise Ombre Glaciale gélant tes ancêtres !
✨ Gandalf le Blanc esquive l'attaque !
  ❤️ Vie de Gandalf le Blanc: 100/100
  ⭐ Expérience: 0

[...]

🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆
✨ FIN DU COMBAT ✨
🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆

👑 Gandalf le Blanc remporte la victoire ! 👑
   Expérience finale: 53
```

## 🛠️ Concepts Python utilisés

- Classes et héritage
- Classes abstraites (ABC)
- Properties (getters/setters)
- Annotations de types
- Dictionnaires
- Gestion aléatoire (random)
- Formatage de texte coloré (ANSI)

## 👨‍💻 Auteur

Projet réalisé dans le cadre d'une évaluation Python - Module POO

## 📝 Licence

Projet éducatif - Libre d'utilisation# La-Guerre-de-Poudlard
