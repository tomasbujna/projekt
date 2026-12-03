class Vozidlo:
    def __init__(self, znacka, farba, typ_paliva):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.palivo = 50

    def jazdi(self):
        if self.palivo >= 10:
            self.palivo -= 10
            print(self.znacka, "jazdi.")
            print("Zostavajuce palivo:", self.palivo, "litrov")
        else:
            print("Vozidlo nema dostatok paliva!")

    def natankuj(self):
        self.palivo += 20
        print(self.znacka, "bolo natankovane.")
        print("Aktualne palivo:", self.palivo, "litrov")

    def vypis_info(self):
        print("Znacka:", self.znacka)
        print("Farba:", self.farba)
        print("Typ paliva:", self.typ_paliva)
        print("Palivo:", self.palivo)

class Auto(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva,
                 pocet_dveri, pocet_miest):
        super().__init__(znacka, farba, typ_paliva)
        self.pocet_dveri = pocet_dveri
        self.pocet_miest = pocet_miest

    def vypis_info(self):
        super().vypis_info()
        print("Pocet dveri:", self.pocet_dveri)
        print("Pocet miest:", self.pocet_miest)

class Dodavka(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva,
                 nosnost, objem):
        super().__init__(znacka, farba, typ_paliva)
        self.nosnost = nosnost
        self.objem = objem

    def vypis_info(self):
        super().vypis_info()
        print("Nosnost:", self.nosnost, "kg")
        print("Objem priestoru:", self.objem, "m3")

class ElektrickeAuto(Auto):
    def __init__(self, znacka, farba, kapacita_baterie,
                 pocet_dveri, pocet_miest):
        super().__init__(znacka, farba, "elektrina",
                         pocet_dveri, pocet_miest)
        self.kapacita_baterie = kapacita_baterie

    def nabijaj(self):
        self.palivo = 100
        print("Elektricke auto je nabite na 100 %.")

    def vypis_info(self):
        super().vypis_info()
        print("Kapacita baterie:", self.kapacita_baterie, "kWh")

class BenzinoveAuto(Auto):
    def __init__(self, znacka, farba, spotreba,
                 pocet_dveri, pocet_miest):
        super().__init__(znacka, farba, "benzin",
                         pocet_dveri, pocet_miest)
        self.spotreba = spotreba

    def vypis_info(self):
        super().vypis_info()
        print("Spotreba:", self.spotreba, "l/100 km")

class NaftoveAuto(Auto):
    def __init__(self, znacka, farba, spotreba,
                 pocet_dveri, pocet_miest):
        super().__init__(znacka, farba, "nafta",
                         pocet_dveri, pocet_miest)
        self.spotreba = spotreba

    def vypis_info(self):
        super().vypis_info()
        print("Spotreba:", self.spotreba, "l/100 km")

print("===== OBYCAJNE AUTO =====")
auto1 = Auto("BMW", "cervena", "benzin", 5, 5)
auto1.vypis_info()

print("\nAuto ide jazdit:")
auto1.jazdi()

print("\nAuto ide tankovat:")
auto1.natankuj()

print("\n===== DODAVKA =====")
dodavka1 = Dodavka("Mercedes", "biela", "nafta", 1200, 10)
dodavka1.vypis_info()
dodavka1.jazdi()

print("\n===== ELEKTRICKE AUTO =====")
elektro1 = ElektrickeAuto("Tesla", "cierna", 75, 4, 5)
elektro1.vypis_info()
elektro1.nabijaj()

print("\n===== BENZINOVE AUTO =====")
benzin1 = BenzinoveAuto("Skoda", "modra", 6.5, 5, 5)
benzin1.vypis_info()
benzin1.jazdi()

print("\n===== NAFTOVE AUTO =====")
nafta1 = NaftoveAuto("Volkswagen", "siva", 5.2, 5, 5)
nafta1.vypis_info()
nafta1.jazdi()
