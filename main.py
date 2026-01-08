# import regisztracio
# regisztracio.regisztracio()

# import sorozat
# velszamok = sorozat.velszamok()
# sorozat.kiir(velszamok)
# nagyobb = sorozat.nagyobb(velszamok)
# sorozat.konzol_ir(nagyobb)
# sorozat.fajlba_ir(nagyobb)

import megrendelok
megrendelok_lista = megrendelok.fajlbeolvasa()
megrendelok.megrendelesek_szama(megrendelok_lista)
megrendelok.krumplifej_citromail_hu(megrendelok_lista)
megrendelok.legutolso_rendeles(megrendelok_lista)