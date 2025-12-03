class Publication:
    def __init__(self, name):
        self.name = name

class Book(Publication):
    def __init__(self, name, author, pages):
        super().__init__(name)
        self.author = author
        self.pages = pages

    def tulosta_tiedot(self):
        print("Kirja:")
        print("  Nimi       :", self.name)
        print("  Kirjailija :", self.author)
        print("  Sivumäärä  :", self.pages)
        print()

class Magazine(Publication):
    def __init__(self, name, editor):
        super().__init__(name)
        self.editor = editor

    def tulosta_tiedot(self):
        print("Lehti:")
        print("  Nimi           :", self.name)
        print("  Päätoimittaja  :", self.editor)
        print()

lehti = Magazine("Aku Ankka", "Aki Hyyppä")
kirja = Book("Hytti n:o 6", "Rosa Liksom", 195)

lehti.tulosta_tiedot()
kirja.tulosta_tiedot()
