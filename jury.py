class Jury:
    def __init__(self, nom):
        self.nom = nom
        self.membres = []
 
    def ajouter_membre(self, enseignant):
        self.membres.append(enseignant)
 
    def __str__(self):
        return f"Jury '{self.nom}' — {len(self.membres)} membre(s)"