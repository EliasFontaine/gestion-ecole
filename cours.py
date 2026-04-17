#test
from eleve import Eleve
class Bulletin:
    def __init__(self, eleve,num_etudiant):
        self.eleve = eleve
        self.notes = []
        self.num_etudiant = num_etudiant

    def ajouter_note(self, note):
        self.notes.append(note)

    def moyenne(self):
        if not self.notes:
            return 0
        return sum(n.valeur for n in self.notes) / len(self.notes)

    def __str__(self):
        return f"{self.eleve} et {self.num_etudiant}"