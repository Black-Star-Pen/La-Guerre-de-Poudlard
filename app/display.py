class Display:

    @staticmethod
    def afficher_stats(joueur):
        """Affiche la vie et l'expérience du joueur"""
        vie_restante = max(0, joueur.vie - joueur.degats)

        couleur_vie = "\033[92m" if vie_restante > 50 else \
                      "\033[93m" if vie_restante > 20 else \
                      "\033[91m"

        print(f" ❤️ Vie de {joueur.nom}: {couleur_vie}{vie_restante}/{joueur.vie}\033[0m")
        print(f" ⭐ Expérience: \033[96m{joueur.experience}\033[0m\n")

    @staticmethod
    def afficher_separation():
        print("\033[90m" + "═" * 60 + "\033[0m")

    @staticmethod
    def intro_combat():
        print("\n" + "⚡" * 30)
        print("\033[93m✨ DÉBUT DU COMBAT ✨\033[0m")
        print("⚡" * 30 + "\n")

    @staticmethod
    def afficher_tour(numero):
        print(f"\n\033[96m━━━ TOUR {numero} ━━━\033[0m\n")

    @staticmethod
    def afficher_frappe(nom):
        print(f"\033[1m🎯 Tour de {nom}\033[0m")

    @staticmethod
    def fin_combat():
        print("\n" + "🏆" * 30)
        print("\033[93m✨ FIN DU COMBAT ✨\033[0m")
        print("🏆" * 30 + "\n")

    @staticmethod
    def afficher_vainqueur(nom, xp):
        print(f"\033[92m👑 {nom} remporte la victoire ! 👑\033[0m")
        print(f" ⭐ Expérience finale: {xp}")
        print("\n" + "═" * 60 + "\n")
