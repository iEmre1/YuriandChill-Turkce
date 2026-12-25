## mod_gorseller.rpy
# Yuri and Chill - sonradan eklenen arka planlar, CG'ler, efektler ve siluetler.
# Kaynaklar:
#   - Doki Doki Summertime modu (izinle). Karakter cizimleri: Satchely, etched,
#     DestinyPvEGal, gurogirl, leemuel01, Olivia Norton, AFriendzonedSkeleton.
#     CG'ler: natsuki_kalem (nCG2) = Sasoura.
#     Arka planlar: kimagure-after, mugenjohncel, neeproject, minikle.
#   - yuri_odasi / kalem_yakin / living_room_kalem: mevcut arka planlardan Gemini ile
#     duzenlendi. 1344x756 gelenler ortadan 1280x720'ye kirpildi (olcekleme yok).

## Arka planlar
image bg yuri_odasi = "mod_assets/bg/yuri_odasi.png"            # Yuri'nin odasi, acik dolap
image bg yuri_ev_gunduz = "mod_assets/bg/yuri_ev_gunduz.png"    # Yuri'nin evinin onu, gunduz (Summertime yh0)
image bg yuri_ev_aksam = "mod_assets/bg/yuri_ev_aksam.png"      # Yuri'nin evinin onu, gun batimi (Summertime yh1)
image bg gece_sokak = "mod_assets/bg/gece_sokak.png"            # Gece, karsi evler (Summertime sh)
image bg kirtasiye = "mod_assets/bg/kirtasiye.png"              # Dukkan ici (Summertime s)

## CG'ler
image cg kalem_yakin = "mod_assets/cg/kalem_yakin.png"          # Etiketli kalemler, yakin cekim
image cg natsuki_kalem e = "mod_assets/cg/natsuki_kalem_e.png"  # Natsuki, eli gogsunde, agzi acik (nCG2)
image cg natsuki_kalem h = "mod_assets/cg/natsuki_kalem_h.png"  # Natsuki, eli gogsunde, kizarmis (nCG2)

## Notr son Yuri (bluzlu, kalemi cevirdigi bolum)
# Doki Doki Summertime. Iki govde: f_govde_on = onden (eller arkada), f_govde_yan = yandan (elleri onde).
# Kafalar: on govde: fa, fb, fx; yan govde: f2e. MPT degil; govde + kafa tek parca birlestirilir.
#   show yuri notr fa          -> normal govde
#   show yuri notr yan f2e     -> yandan duran govde
# Not: Ren'Py ekrandaki ozellikleri korur; 'yan'dan sonra normal govdeye donmek icin once
#   'hide yuri' ya da sahne degisimi gerekir (bu sahnede yan son goruntu oldugu icin gerek yok).
# Govde gorselleri 2048x2048; kafalarla (960x960) hizalansin diye kodda 960'a kucultulur. -1: boyundaki ek cizgisini kapatir.
# yan govdesi yandan durur: sadece f2* kafalar oturur.
image yuri notr fa = Composite((960, 960), (0, -1), Transform("mod_assets/yuri_notr/f_govde_on.png", size=(960, 960)), (0, 0), "mod_assets/yuri_notr/fa.png")
image yuri notr fb = Composite((960, 960), (0, -1), Transform("mod_assets/yuri_notr/f_govde_on.png", size=(960, 960)), (0, 0), "mod_assets/yuri_notr/fb.png")
image yuri notr fx = Composite((960, 960), (0, -1), Transform("mod_assets/yuri_notr/f_govde_on.png", size=(960, 960)), (0, 0), "mod_assets/yuri_notr/fx.png")
image yuri notr yan f2e = Composite((960, 960), (0, -1), Transform("mod_assets/yuri_notr/f_govde_yan.png", size=(960, 960)), (0, 0), "mod_assets/yuri_notr/f2e.png")

## Efektler
image kalem_el = "mod_assets/efekt/kalem_el.png"                # Birinci sahis, kalem tutan el
image goz_kapagi = "mod_assets/efekt/goz_kapagi.png"            # Goz kapanma cercevesi

## Siluetler
image siluet yuri_siyah = "mod_assets/siluet/yuri_siyah.png"
image siluet yuri_soluk = "mod_assets/siluet/yuri_soluk.png"

# Catidaki kucuk siluet (gece_sokak arka planindaki orta evin mahyasi).
transform cati_siluet:
    xanchor 0.5 yanchor 1.0 xpos 372 ypos 100 zoom 0.085
    alpha 0.0
    linear 1.5 alpha 1.0

# Goz kapanirken cerceve yavasca kararir.
transform goz_kapan:
    alpha 0.0
    ease 0.6 alpha 1.0
