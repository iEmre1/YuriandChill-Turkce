# Player preferences for the OG dialogue and poem screens.

default persistent.high_contrast = False
default persistent.reduce_transparency = False
default persistent.use_alt_poem_font = False

init python:
    # Textbox and namebox are about 2/3 alpha. Use the alpha
    # for opaque backing while retaining softened edges and cutouts.
    _dialogue_backing_mask = Matrix([
        0, 0, 0, 0,
        0, 0, 0, 0,
        0, 0, 0, 0,
        0, 0, 0, 1.5,
    ])

    def accessible_dialogue_panel(art, backing_color):
        mask = Transform(art, matrixcolor=_dialogue_backing_mask)

        if persistent.high_contrast:
            color = "#211b21" if persistent.reduce_transparency else "#211b21ee"
            return AlphaMask(Solid(color), mask)

        panel = Fixed()
        panel.add(AlphaMask(Solid(backing_color), mask))
        panel.add(art)
        return panel

screen accessibility_preferences():
    vbox:
        spacing 16

        vbox:
            style_prefix "check"
            xsize 680
            textbutton _("Yüksek Kontrastlı Metin Kutusu"):
                action ToggleField(persistent, "high_contrast")
            text _("Pembe metin kutusu yerine koyu renkli bir kutu kullanır; yazılar daha kolay okunur.") style "pref_aciklama_text"

        vbox:
            style_prefix "check"
            xsize 680
            textbutton _("Metin Kutusu Şeffaflığını Azalt"):
                action ToggleField(persistent, "reduce_transparency")
            text _("Metin kutusunun arkasındaki sahne görünmez, kutu tamamen dolu olur.") style "pref_aciklama_text"

        vbox:
            style_prefix "check"
            xsize 680
            textbutton _("Okunaklı El Yazısı"):
                action ToggleField(persistent, "use_alt_poem_font")
            text _("Yuri'nin etiketleri ve notlar el yazısı yerine düz yazıyla gösterilir.") style "pref_aciklama_text"

        vbox:
            style_prefix "check"
            xsize 680
            textbutton _("Sesli Okuma"):
                action Preference("self voicing", "toggle")
            text _("Ekrandaki yazıları bilgisayarın konuşma sesiyle okur. Kısayol: V tuşu.") style "pref_aciklama_text"

        if renpy.has_screen("_accessibility"):
            vbox:
                xsize 680
                textbutton _("Gelişmiş Yazı Ayarları..."):
                    style "ayar_sekme_button"
                    text_style "ayar_sekme_button_text"
                    action Show("_accessibility")
                text _("Yazı tipi, yazı boyutu ve satır aralığı gibi ayrıntılı ayarları açar. Kısayol: Shift + A.") style "pref_aciklama_text"
