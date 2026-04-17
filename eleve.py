class Eleve:
    def __init__(self,nom,nom_famille):
        self.nom = nom
        self.nom_famille = nom_famille

    def __str__(self):
        return f"{self.nom} {self.nom_famille}"


