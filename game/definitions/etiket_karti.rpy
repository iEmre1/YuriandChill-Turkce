# Etiket karti (mod hikayesi).
# Yuri'nin kalemlere yapistirdigi etiketleri DDLC'nin siir kagidi ve
# Yuri'nin el yazisi fontuyla ekranin ust kisminda gosterir.
# Hikaye metnine dokunmaz; anlatim satiri ekranda kalirken kart da gorunur.
#
# Kullanim:
#     show screen etiket_karti("[player] - kulüp odası\ntitrek tuttu, 9/10")
#     show screen etiket_karti("...", aci=3)      # karti farkli egimle goster
#     show screen etiket_karti("...", x=1000)     # ortada karakter varsa yana al
#     hide screen etiket_karti
#
# Ayni ekran tekrar gosterilirse (yeni metinle) kart yeniden duser.

# DDLC'nin siir kagidindan bir parca; kartin zemini.
image etiket_kagit = Crop((90, 140, 620, 230), "images/bg/poem.jpg")

transform etiket_dus(aci=-2):
    subpixel True
    xanchor 0.5 yanchor 0.5
    on show, replace:
        alpha 0.0 yoffset -40 rotate (aci - 6)
        easein 0.35 alpha 1.0 yoffset 0 rotate aci
    on hide:
        easeout 0.25 alpha 0.0 yoffset 20

screen etiket_karti(metin, aci=-2, x=640):
    zorder 50

    fixed at etiket_dus(aci):
        xpos x ypos 200
        fit_first True

        frame:
            style "etiket_frame"
            # Erisilebilirlik > Okunakli El Yazisi aciksa duz yazi.
            text metin style ("etiket_duz_text" if persistent.use_alt_poem_font else "etiket_yuri_text")

        # Kagit bant (kartin ustune yapistirilmis gibi)
        add Solid("#efe2b4d0") xsize 130 ysize 30 xalign 0.5 yoffset -14

style etiket_frame is default:
    background Frame("etiket_kagit", 20, 20)
    padding (46, 34, 46, 30)
    xminimum 420
    xmaximum 760

style etiket_yuri_text is default:
    font "gui/font/y1.ttf"
    size 34
    color "#2a2140"
    outlines []
    text_align 0.5
    xalign 0.5
    line_spacing 6

style etiket_duz_text is etiket_yuri_text:
    font gui.default_font
    size 28
