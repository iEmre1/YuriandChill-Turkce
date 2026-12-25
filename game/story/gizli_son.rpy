## gizli_son.rpy
# Yuri and Chill - gorulen sonlarin kaydi ve gizli Monika sonu.
# Bes sonun hepsi gorulunce, bir sonraki "Yeni Oyun"da hikaye yerine gizli son oynar (bir kez).

default persistent.gorulen_sonlar = set()
default persistent.gizli_son_goruldu = False

# Bitis ekranindaki ad karti (endgame bunu gosterir, sonra sifirlar).
default son_basligi = None

init python:
    TUM_SONLAR = ("iyi", "notr", "takip", "natsuki", "sacma")

    SON_BASLIKLARI = {
        "iyi": "Kalemin En Özel Parçası",
        "notr": "Mürekkep Kokusu",
        "takip": "Kaçtın Ama Kalemlerin Kaçamadı",
        "natsuki": "Kalem Soruşturması",
        "sacma": "Sadece Bir Kalem",
        "gizli": "Asıl Kalem Takıntılı Sensin",
    }

    # hikaye.rpy icinde "kalem" kelimesinin gecme sayisi (Monika soyluyor).
    # Hikaye degisirse bu sayiyi guncelleyin.
    KALEM_SAYISI = 174

    def son_kaydet(ad):
        # Persistent'in degistigini Ren'Py fark etsin diye yeni bir kume atanir.
        persistent.gorulen_sonlar = set(persistent.gorulen_sonlar or ()) | {ad}
        store.son_basligi = SON_BASLIKLARI.get(ad)

    # Dorduncu duvar: gizli sondan sonra oyun klasorune Yuri'den bir not yazilir
    # (DDLC'deki "hxppy thxughts" gelenegi). Dosya zaten varsa dokunulmaz.
    def yuri_notu_yaz():
        import os
        ad = persistent.playername or store.player or "sen"
        metin = (
            "Sevgili %s,\n\n"
            "Bunu okuyorsan, beş sonun hepsini görmüşsün demektir.\n"
            "Monika söyledi. Monika her şeyi söyler.\n\n"
            "Sana bir şiir yazdım. Senin kalemlerinden biriyle.\n"
            "Hangisi olduğunu sorma.\n\n"
            "        Mürekkep\n\n"
            "    Elinin sıcaklığı hâlâ gövdesinde,\n"
            "    ucunda adının ilk harfi.\n"
            "    Kâğıda bastırdığımda\n"
            "    senin bastırdığın gibi değil;\n"
            "    daha yavaş, daha derin.\n"
            "    Bitince saklayacağım boş kovanını,\n"
            "    çünkü bazı şeyler\n"
            "    biter ama atılmaz.\n\n"
            "Kalemini geri istersen gelip alabilirsin.\n"
            "Evdeyim.\n"
            "Hep evdeyim.\n\n"
            "— Yuri\n\n"
            "Not: Etiketini değiştirmedim. Hâlâ 'çok sıcak' yazıyor.\n"
        ) % ad
        try:
            if renpy.android:
                yol = os.path.join(os.environ["ANDROID_PUBLIC"], "yuri_notu.txt")
            else:
                yol = os.path.join(config.basedir, "yuri_notu.txt")
            if not os.path.exists(yol):
                with open(yol, "w", encoding="utf-8") as f:
                    f.write(metin)
        except Exception:
            pass

    def gorulen_son_sayisi():
        return len([s for s in TUM_SONLAR if s in (persistent.gorulen_sonlar or ())])

    def gizli_son_acik():
        return gorulen_son_sayisi() == len(TUM_SONLAR) and not persistent.gizli_son_goruldu


label gizli_son:

    scene black
    $ renpy.pause(1.5, hard=True)
    play music m1
    scene bg club_day
    with dissolve_scene_full

    "Kulüp odası."
    "Ama kimse yoktu."
    "Ne Sayori, ne Natsuki, ne de Yuri."
    "Sadece pencerenin önünde duran biri."

    show monika forward mb zorder 2 at t11
    m "Merhaba, [player]."
    show monika ma
    mc "Monika? Diğerleri nerede?"
    show monika lpoint n1 mh e1a b1f
    m "Biraz dinleniyorlar."
    m "Beş sonun hepsini gördün. Onları epey yordun."
    show monika md
    mc "Beş son mu?"
    show monika mh e4a b3b
    m "Saydım, biliyor musun?"
    m "Yuri'ye kalemini hediye ettiğin son."
    m "Morgda uyandığın son. Uyanmak değil aslında, ama sen anladın."
    m "Kalemlerinin aylarca kaybolduğu son."
    m "Natsuki'yle kalem soruşturması yaptığın son."
    m "Ve benim bütün kalemleri sildiğim son."
    show monika md
    m "En sevdiğim oydu. Kabul ediyorum."

    show monika lpoint mb e1d b1a
    m "Ama bir şey dikkatimi çekti, [player]."
    m "Hikâyenin dosyasını açtım."
    m "hikaye.rpy."
    show monika forward mb e1d b1a
    m "İçinde tam [KALEM_SAYISI] kere 'kalem' yazıyor."
    show monika mh e1a b1f
    m "[KALEM_SAYISI] kere!"
    m "Bu dosyada benim adım bile bu kadar geçmiyor."
    show monika md
    mc "Bunu neden bana anlatıyorsun?"

    show monika mh e2b
    m "Çünkü bu oyunu oynayan tek kişi sensin."
    m "Ekranın başındaki sen."
    m "Beş sonu da merak edip tek tek açtın."
    m "Bu da demek oluyor ki..."
    show monika lpoint n1 mh e4a b3b
    m "...asıl kalem takıntısı olan sensin."
    show monika ma

    "..."
    mc "Hayır."
    show monika e4a mh
    m "Evet."
    m "Yuri seninle gurur duyardı."
    show monika md

    show monika forward mb e1d b1a
    m "Neyse. Sana bir hediyem var."
    show monika ma
    "Monika masasının çekmecesini açtı."
    "İçinden bir kalem çıkardı."
    "Üzerinde küçük bir etiket vardı."
    show screen etiket_karti("[player] - ekranın başı\nbeş son, tek kalem. 10/10", aci=-2, x=1000)
    "{i}\"[player] - ekranın başı - beş son, tek kalem. 10/10\"{/i}"
    hide screen etiket_karti

    show monika lpoint mb e1d b1a
    m "Bunu Yuri'den aldım."
    m "Merak etme, haberi yok."
    show monika ma
    mc "Monika, bu çalıntı."
    show monika mh e1a b1f
    m "Bu kulüpte herkes biraz hırsız, [player]."
    m "Ben de kalbini çaldım, değil mi?"
    show monika md
    "Bu cümleyi kurduğuna inanamadım."

    show monika lpoint mb e1d b1a
    m "Ha, bir de..."
    m "Oyunun klasörüne bir bak."
    m "Yuri sana bir not bırakmış. Ben değil. Yemin ederim."
    show monika ma
    $ yuri_notu_yaz()

    show monika mh e2b
    m "Şimdi git. Kalemini kullan."
    m "Bir şiir yaz. Bir mod yaz. Ne istersen."
    m "Sadece..."
    show monika lpoint n1 mh e1a b1f
    m "...bir dahaki sefere başka bir şey hakkında olsun."
    m "Lütfen."
    show monika ma

    stop music fadeout 3.0
    $ persistent.gizli_son_goruldu = True
    $ son_basligi = SON_BASLIKLARI["gizli"]

    # --- Sayori: "kalemler bana öyle diyor" ---------------------------
    scene black
    with dissolve_scene_full
    $ renpy.pause(1.5, hard=True)

    scene bg clubroom_dusk
    with dissolve_scene_full

    "Kulüp odası. Okuldan sonra."
    "Herkes gitmişti."
    "Neredeyse herkes."

    show sayori turned mb zorder 2 at t11
    s "..."
    "Sayori masasında oturmuş, önündeki bir avuç kalemle konuşuyordu."
    show sayori mh e4a
    s "Evet, evet. Biliyorum."
    s "Ona söylemedim."
    show sayori n2 mi e2d b1b
    s "Yuri'nin kalemleri aldığını mı? Hayır, onu da söylemedim."
    show sayori e1a md
    s "..."
    show sayori lup mf e2a
    s "Ne? [player]'ın kalemi gerçekten o kadar sıcak mıymış?"
    show sayori n1 e4a b1a mh
    s "Ehehe~ Yuri'ye söylemeyin ama ben de biraz merak ediyorum."
    show sayori e1a md
    "Sayori bir kalemi kulağına götürüp dinledi."
    "Sonra başını kaldırdı ve doğrudan ekrana baktı."
    show sayori mh e4a
    s "Sen de duyuyor musun onları?"
    show sayori e1a md
    s "Hep söyledim ama kimse inanmadı."
    show sayori tap n2 m4 e2 b2
    s "Kalemler her şeyi biliyor."
    show sayori m2
    s "..."
    show sayori m1 e1 b1
    s "Şşş. Bunu da onlar söyledi."

    scene black
    with dissolve_scene_full
    return
