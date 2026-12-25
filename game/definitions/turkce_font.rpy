# Turkce karakter destegi.
#
# 1) Fontlar modla birlikte gelir.
#    DDLC'nin orijinal fonts.rpa dosyasindaki fontlarda s, g, i (noktasiz), I (noktali) gibi
#    harfler yok. Oyuncunun bilgisayarindaki fonts.rpa orijinalse Turkce harfler gorunmez.
#    Bu yuzden Turkce harfli kopyalar game/mod_assets/font/ icinde (mod_assets.rpa ile paketlenir)
#    ve her "gui/font/..." istegi bu kopyalara yonlendirilir. Kodda font yollarini degistirmeye
#    gerek yoktur; Ren'Py her font dosyasini yuklerken config.font_replacement_map'e bakar
#    (FontGroup icindeki fontlar dahil).
init -20 python:
    def _turkce_font_haritasi():
        dosyalar = [
            "Aller_Rg.ttf", "F25_Bank_Printer.ttf", "Halogen.ttf", "RifficFree-Bold.ttf",
            "Vera.ttf", "VerilySerifMono.otf", "m1.ttf", "n1.ttf", "s1.ttf",
            "y1.ttf", "y2.ttf", "y3.ttf",
        ]
        for dosya in dosyalar:
            yeni = "mod_assets/font/" + dosya
            # Kodda farkli buyuk/kucuk harf yazimlari gecebiliyor (or. m1.TTF / m1.ttf).
            eski_adlar = set(["gui/font/" + dosya, "gui/font/" + dosya.lower()])
            ad, uzanti = dosya.rsplit(".", 1)
            eski_adlar.add("gui/font/" + ad + "." + uzanti.upper())
            for eski in eski_adlar:
                for kalin in (False, True):
                    for egik in (False, True):
                        config.font_replacement_map[(eski, kalin, egik)] = (yeni, kalin, egik)

    _turkce_font_haritasi()

# 2) Halogen fontunda (ayar ve menu yazilari) "İ" harfi (U+0130) yok; bu harf icin
#    Aller'a duser. Diger tum harfler Halogen'den gelir.
init -10 python:
    gui_halogen_tr = FontGroup().add("gui/font/Aller_Rg.ttf", 0x0130, 0x0130).add("gui/font/Halogen.ttf", None, None)
