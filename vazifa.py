class Murabiy:
    def __init__(self, ism, sport):
        self.ism = ism
        self.sport = sport

    def malumot(self):
        return f"{self.ism} — {self.sport}"


class Sportchi:
    def __init__(self, ism, yosh, murabiy):
        self.ism = ism
        self.yosh = yosh
        self.murabiy = murabiy

    def malumot(self):
        return (f"{self.ism} ({self.yosh} yosh) — "
                f"murabiy: {self.murabiy.ism} ({self.murabiy.sport})")

    def saqlash(self):
        with open("sportchilar.txt", "a", encoding="utf-8") as f:
            f.write(self.malumot() + "\n")


murabiy1 = Murabiy("Pep Guardiola", "Futbol")
murabiy2 = Murabiy("Greg Popovich", "Basketbol")

sportchilar = [
    Sportchi("Mbappe", 25, murabiy1),
    Sportchi("Haaland", 24, murabiy1),
    Sportchi("Tim Duncan", 48, murabiy2),
    Sportchi("Manu Ginobili", 48, murabiy2),
]

for s in sportchilar:
    print(s.malumot())
    s.saqlash()

print("\n--- sportchilar.txt ---")
with open("sportchilar.txt", "r", encoding="utf-8") as f:
    print(f.read())