class StickyNotesApp:
    def __init__(self):
        self.notes = []

    def add_note(self, note):
        if note.strip() == "":
            return False
        self.notes.append(note)
        return True

    def delete_note(self, note):
        if note in self.notes:
            self.notes.remove(note)
            return True
        return False

    def edit_note(self, old_note, new_note):
        if old_note in self.notes and new_note.strip() != "":
            index = self.notes.index(old_note)
            self.notes[index] = new_note
            return True
        return False

    def get_all_notes(self):
        return self.notes
