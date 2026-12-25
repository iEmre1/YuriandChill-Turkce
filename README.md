# Yuri and Chill – Türkçe DDLC Modu

Yuri and Chill, Doki Doki Literature Club için hazırlanmış, tamamen Türkçe bir hayran modudur. Bu depo modun kaynak kodunu içerir.

- Nexus Mods sayfası: https://www.nexusmods.com/dokidokiliteratureclub/mods/49
- Oynamak için hazır paketi Nexus sayfasından indirin. Bu depo, modu kaynaktan derlemek isteyenler içindir.

Bu mod Team Salvato ile bağlantılı olmayan, resmî olmayan bir hayran yapımıdır. Oynamak için Doki Doki Literature Club gerekir (https://ddlc.moe ya da Steam, ücretsiz).

## Kaynaktan derleme

Gerekenler:
- Ren'Py 8.6.2 SDK: https://www.renpy.org
- Doki Doki Literature Club (PC sürümü)

Adımlar:
1. Bu depoyu Ren'Py SDK'nın proje klasörüne indirin ya da kopyalayın.
2. DDLC'nin `game` klasöründeki `images.rpa`, `audio.rpa` ve `fonts.rpa` dosyalarını bu projenin `game` klasörüne kopyalayın. Bu dosyalar Team Salvato'ya aittir; depoda ve modun paketinde bulunmazlar.
3. Ren'Py Launcher'ı açın, projeyi seçin ve **Build Distributions** > **Ren'Py 8 DDLC Compliant Mod** (`Renpy8-DDLCMod`) ile paketi oluşturun.
   Komut satırından: `lib/py3-windows-x86_64/python.exe -I renpy.py launcher distribute <proje klasörü> --package Renpy8-DDLCMod`
4. Çıkan zip'i `araclar/paket_duzenle.py` ile son hâline getirin (SDK klasöründen çalıştırın):
   `lib/py3-windows-x86_64/python.exe -I <proje klasörü>/araclar/paket_duzenle.py <SDK klasörü> <Ren'Py'nin zip'i> <çıktı zip'i>`
   Bu betik zip'in üst klasörünü kaldırır ve eski bir Ren'Py 7 mod kalıntısıyla çakışabilen tek bir motor dosyasını (`renpy/common/00layeredimage`) uyumlu hâle getirir.

Paketteki `DDLC.exe`, `lib/` ve `renpy/` klasörleri değiştirilmemiş Ren'Py 8.6.2 motorudur (kaynak: https://github.com/renpy/renpy, Python yapısı: https://github.com/renpy/renpy-build).

## Emeği geçenler

Tam liste oyundaki **Yapımcılar** ekranında ve `credits.txt` dosyasındadır.

- Yapımcı: ~Emre
- This mod was made possible by bronya_rand's DDLC Mod Template 2.0: https://github.com/Bronya-Rand/DDLCModTemplate2.0
- Mood Pose Tool v1.1.1 — Chronos, Yagamirai
- Doki Doki Literature Club — Team Salvato

---

## Yuri and Chill – Turkish DDLC mod (English)

A fully Turkish fan mod for Doki Doki Literature Club. This repository contains the mod's source code. The ready-to-play package is on Nexus Mods: https://www.nexusmods.com/dokidokiliteratureclub/mods/49

Not affiliated with Team Salvato. Requires Doki Doki Literature Club (free at https://ddlc.moe or on Steam).

Building from source:
1. Use the Ren'Py 8.6.2 SDK (https://www.renpy.org).
2. Copy `images.rpa`, `audio.rpa` and `fonts.rpa` from your DDLC `game` folder into this project's `game` folder (they belong to Team Salvato and are not included).
3. In the Ren'Py Launcher: Build Distributions > "Ren'Py 8 DDLC Compliant Mod" (`Renpy8-DDLCMod`).
4. Run `araclar/paket_duzenle.py` on the resulting zip (see the Turkish steps above for the exact command).

The `DDLC.exe`, `lib/` and `renpy/` folders in the package are the unmodified Ren'Py 8.6.2 runtime.
