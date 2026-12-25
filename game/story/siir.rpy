## siir.rpy
# Yuri and Chill - siir oyunu baglantilari.
#   gun_sonu_siir(bolum) : gunun sonunda siir yazma (DDLC siir mini oyunu).
#   siir_tepkisi(bolum)  : ertesi sabah, siiri en cok begenen kizin kisa tepkisi.
# bolum: 0 = 1. gun sonu, 2 = 2. gun sonu. (Template'te 1. bolum ch1_choice ister;
# bizde ch1_choice "monika" olabildigi icin 1 kullanilmiyor.)


label gun_sonu_siir(bolum=0):

    stop music fadeout 2.0
    scene black
    with dissolve_scene_full

    "O gece masama oturdum."
    "Monika herkesten yarın kulübe bir şiir getirmesini istemişti."
    if bolum == 0:
        "Cebimdeki etiketli kalemi çıkardım."
        "Bir süre ona baktım."
        "Sonra çekmeceden başka bir kalem aldım. Ne olur ne olmaz."
    else:
        "Bu sefer kalemi elimden hiç bırakmadım."
        "Parmaklarım ağrıyana kadar sıktım."

    $ chapter = bolum
    $ _siir_kaydediliyor = []
    call poem
    $ siir_kelimeleri[bolum] = list(_siir_kaydediliyor or [])
    $ _siir_kaydediliyor = None
    return


label siir_tepkisi(bolum=0):

    $ siir_kazanan = poemwinner.get(bolum, "sayori")

    "Kulüp odasına girdim. Çantamda dün gece yazdığım şiir vardı."

    # MC'nin siiri: dun gece secilen kelimelerden olusur.
    $ siirim = siir_olustur(bolum)
    if siirim is not None:
        "Kâğıdı açıp bir kez daha baktım."
        $ siirim.show(music=False)
        "...Gece yarısı yazınca böyle oluyor."

    if siir_kazanan == "yuri":
        show yuri turned mb e1a b1a zorder 2 at t11
        if bolum == 0:
            y "Şiirini... okuyabilir miyim?"
            show yuri ma
            "Yuri şiirimi iki eliyle, kutsal bir metin tutar gibi aldı."
            "Okudu."
            "Sonra kâğıdı burnuna yaklaştırdı ve kokladı."
            show yuri turned mh e4a b2a
            y "Bu şiiri hangi kalemle yazdın?"
            show yuri md
            mc "Neden onu soruyorsun?"
            show yuri shy n4 m4 e2 b2
            y "S-Sadece merak ettim..."
            show yuri m1
            "Kâğıdı bana geri vermedi."
        else:
            y "Bugünkü şiirin..."
            show yuri turned mh e1a b1a
            y "...dünkünden daha derin."
            y "Özellikle 'ucu kırık kalem' dizesi."
            show yuri shy n4 m4 e2 b2
            y "Beni... çok etkiledi."
            show yuri m1
            "Yuri şiirimi katladı ve çantasına koydu."
            "Sonra çantasından küçük bir etiket çıkarıp üstüne yapıştırdı."
        show yuri at thide
        hide yuri

    elif siir_kazanan == "natsuki":
        show natsuki turned lhip mh b1c zorder 2 at t11
        if bolum == 0:
            n "Ver bakayım şunu."
            show natsuki md
            "Natsuki şiirimi elimden çekip aldı."
            show natsuki mh e4a b1f
            n "Hmm. Kısa. Sade. Fena değil."
            show natsuki mh e1g
            n "Ama şu 'mürekkep gibi akan gözlerin' kısmı ne lan?"
            show natsuki md
            mc "Edebi bir imge?"
            show natsuki n5 mg e1h b1f
            n "Yuri'den bulaştı bu sana. Belli."
            show natsuki md
            "Şiirimi göğsüme fırlattı ve manga köşesine döndü."
        else:
            n "Yine mi şiir?"
            show natsuki mh e4a b1f
            n "'Kalbim kurşun kalem gibi, ucu sende.'"
            show natsuki n5 mg e1h b1f
            n "Bu hayatımda okuduğum en kötü cümle."
            show natsuki md
            mc "Teşekkürler."
            show natsuki mh e1g
            n "Övmedim!"
            show natsuki mc b1a e1a
            n "...Ama ezberledim. Sorun mu var?"
            show natsuki ma
        show natsuki at thide
        hide natsuki

    else:
        show sayori turned mb zorder 2 at t11
        if bolum == 0:
            s "Ooo, [player] şiir yazmış!"
            show sayori lup mf e2a
            s "Okuyabilir miyim? Okuyorum!"
            show sayori e1a md
            "Sayori şiirimi kaptı ve dudaklarını oynatarak okudu."
            show sayori n2 mi e2d b1b
            s "Çok tatlı olmuş!"
            s "Ama... neden her dizede bir kalem geçiyor?"
            show sayori mj
            mc "Geçiyor mu?"
            show sayori n1 e4a b1a mh
            s "Yedi kere. Saydım."
            show sayori e1a md
            "Saymış."
        else:
            s "[player]! Yeni şiir!"
            show sayori lup mf e2a
            s "Bu seferki daha da çok kalem dolu!"
            show sayori e1a md
            mc "Bilinçli değil."
            show sayori n1 e4a b1a mh
            s "Bence sen bu şiiri Yuri'ye yazıyorsun."
            show sayori e1a md
            "Kızardım."
            show sayori lup mf e2a
            s "Biliyordum!"
            show sayori e1a md
        show sayori at thide
        hide sayori

    return


## MC'nin siiri
# Siir oyununda secilen kelimeler kaydedilir (template koduna dokunmadan: kelime
# veritabaninin get_word cagrisi dinlenir) ve ertesi sabah kagit uzerinde gosterilir.
default siir_kelimeleri = {}
default _siir_kaydediliyor = None

style mc_text is monika_text:
    size 34

init 2 python:
    _asil_get_word = poem_word_db.get_word

    def _kayitli_get_word(kelime):
        if store._siir_kaydediliyor is not None:
            store._siir_kaydediliyor.append(kelime)
        return _asil_get_word(kelime)

    poem_word_db.get_word = _kayitli_get_word

    def _tr_buyuk_ilk(s):
        # Turkce buyuk harf: i -> İ, ı -> I
        if not s:
            return s
        ilk = {"i": "İ", "ı": "I"}.get(s[0], s[0].upper())
        return ilk + s[1:]

    def siir_olustur(bolum):
        kelimeler = list(store.siir_kelimeleri.get(bolum, []))
        if len(kelimeler) < 4:
            return None
        satirlar = []
        for i in range(0, len(kelimeler), 4):
            satirlar.append(_tr_buyuk_ilk(" ".join(kelimeler[i:i + 4])))
        metin = ",\n".join(satirlar) + "."
        baslik = _tr_buyuk_ilk(kelimeler[0])
        return Poem("mc", text=metin, title=baslik)


## Turkce siir kelimeleri
# Template'in Ingilizce DDLC kelimeleri silinip yerine bunlar konur.
# add_word(kelime, Sayori, Natsuki, Yuri): en cok sevenin puani 3.
# Oyun her siirde 200 farkli kelime gosterdigi icin en az 200 kelime gerekir.
init 1 python:
    poem_word_db.words = []

    _sayori_kelimeleri = [
        "güneş", "gülümseme", "sarılmak", "mutluluk", "arkadaş", "sabah", "gökkuşağı",
        "çiçek", "bulut", "kahvaltı", "uyku", "pijama", "sıcacık", "neşe", "kahkaha",
        "piknik", "kuş", "yaz", "bahar", "şemsiye", "oyun", "dans", "şarkı", "hediye",
        "sevinç", "umut", "ışık", "rüya", "battaniye", "salıncak", "hatıra", "kelebek",
        "deniz", "kumsal", "balon", "bisiklet", "tatil", "dostluk", "mektup", "telaş",
        "uykucu", "pastel", "ılık", "papatya", "ayçiçeği", "kıkırdamak", "el ele",
        "çocukluk", "park", "yaprak", "pencere", "sabah güneşi", "yağmur", "su birikintisi",
        "ekmek", "reçel", "yastık", "komşu", "okul yolu", "zil", "teneffüs", "beraber",
        "kucak", "şımarık", "parlak", "geç kalmak", "unutkan", "tebessüm",
    ]
    _natsuki_kelimeleri = [
        "pembe", "şeker", "kek", "kurabiye", "çikolata", "krema", "şekerleme", "kedi",
        "yavru", "kurdele", "tatlı", "kabarık", "manga", "çizgi film", "pofuduk", "çilek",
        "jöle", "lolipop", "bonbon", "prenses", "panda", "tavşan", "ponpon", "fırfır",
        "parıltı", "kalp", "zıplamak", "kızgın", "inat", "çığlık", "tekme", "yumruk",
        "kavga", "kıskanç", "pasta", "fırın", "şurup", "karamel", "lokum", "turta",
        "oyuncak", "pelüş", "toka", "etek", "minik", "kedicik", "mırlamak", "boncuk",
        "simli", "çıkartma", "pembe kalem", "kalem kutusu", "hıh", "bıyık", "patlamış mısır",
        "sakız", "muz", "kirpi", "hamster", "uğur böceği", "dondurma", "bisküvi", "pudra",
        "fiyonk", "yanak", "sinir", "mızmız", "aptal",
    ]
    _yuri_kelimeleri = [
        "mürekkep", "kalem", "dolma kalem", "tükenmez", "kurşun kalem", "uç", "kâğıt",
        "sayfa", "satır", "mum", "gölge", "melankoli", "sonsuzluk", "tutku", "takıntı",
        "bıçak", "fısıltı", "sis", "labirent", "ayna", "karanlık", "gece", "ruh", "kader",
        "hapsolmak", "girdap", "zehir", "uçurum", "gizem", "kâbus", "hayalet", "mezarlık",
        "fırtına", "derin", "yakıcı", "çok sıcak", "titrek", "parmak", "dokunuş", "koku",
        "vanilya", "çay", "kitap", "roman", "kütüphane", "metafor", "yalnızlık", "sessizlik",
        "mor", "kadife", "koleksiyon", "etiket", "arşiv", "sır", "itiraf", "ebedi", "yara",
        "diş izi", "imza", "el yazısı", "kaligrafi", "parşömen", "mühür", "basınç", "akış",
        "çiğnemek", "saplantı", "kırmızı", "nabız", "kapan",
    ]

    # Ikinci sevenin puani sirayla 1 ya da 2 (DDLC'deki gibi karisik ama her acilista ayni).
    for _i, _k in enumerate(_sayori_kelimeleri):
        poem_word_db.add_word(_k, 3, 1 + _i % 2, 1)
    for _i, _k in enumerate(_natsuki_kelimeleri):
        poem_word_db.add_word(_k, 1 + _i % 2, 3, 1)
    for _i, _k in enumerate(_yuri_kelimeleri):
        poem_word_db.add_word(_k, 1 + (_i % 3 == 0), 1, 3)
