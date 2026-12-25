## turkce_metinler.rpy
# Ren'Py'nin kendi icinde tanimli onay pencerelerinin (Cik, Kaydin uzerine yaz,
# Ana menuye don vb.) Turkce karsiliklari. Ren'Py bunlari cok erken tanimlar;
# burada normal init asamasinda ustune yazilir.

init python:
    layout.ARE_YOU_SURE = "Emin misin?"
    layout.DELETE_SAVE = "Bu kaydı silmek istediğine emin misin?"
    layout.OVERWRITE_SAVE = "Bu kaydın üzerine yazmak istediğine emin misin?"
    layout.LOADING = "Yükleme yaparsan kaydedilmemiş ilerlemen kaybolacak.\nBunu yapmak istediğine emin misin?"
    layout.QUIT = "Çıkmak istediğine emin misin?"
    layout.MAIN_MENU = "Ana menüye dönmek istediğine emin misin?\nKaydedilmemiş ilerlemen kaybolacak."
    layout.CONTINUE = "Kaldığın yerden devam etmek istediğine emin misin?"
    layout.END_REPLAY = "Tekrarı bitirmek istediğine emin misin?"
    layout.SLOW_SKIP = "İleri sarmaya başlamak istediğine emin misin?"
    layout.FAST_SKIP_SEEN = "Bir sonraki seçime kadar ileri sarmak istediğine emin misin?"
    layout.FAST_SKIP_UNSEEN = "Okunmamış metinleri bir sonraki seçime kadar geçmek istediğine emin misin?"
