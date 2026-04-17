class Bulletin:
    def __init__(self, eleve):
        self.eleve = eleve
        self.notes = []

    def ajouter_note(self, note):
        self.notes.append(note)

    def moyenne(self):
        if not self.notes:
            return 0
        return sum(n.valeur for n in self.notes) / len(self.notes)