#dátum$rendelés száma$e-mail cím
class Adatok:
    def __init__(self, datum, rendeles_szama:int, email_cim):
        self.datum = datum
        self.rendeles_szama = int(rendeles_szama)
        self.email_cim = email_cim

    def __str__(self):
        txt = f"{self.datum}, {self.rendeles_szama}, {self.email_cim}"
        return txt