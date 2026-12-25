"""Ren'Py'nin urettigi DDLC paketini oyuncu icin kolay kurulur hale getirir.

1. Zip'in icindeki ust klasoru kaldirir: zip acilinca game/, lib/, renpy/, DDLC.exe ...
   dogrudan cikar; oyuncu hepsini DDLC klasorune atip "degistir" der.
2. Eski mod kalintisi cakismasini onler: Ren'Py 7 tabanli bir mod kurulmus DDLC
   klasorunde renpy/common/00layeredimage.rpy kalir ve Ren'Py 8'in
   00layeredimage_ren.py dosyasiyla cakisip oyunu acilmaz yapar. Pakete ayni dosyayi
   eski adiyla (.rpy, Ren'Py'nin kendi ren_py_to_rpy donusturucusuyla) koyar ve
   _ren.py'yi cikarir; boylece zip eski dosyanin uzerine yazar.

Kullanim (SDK'nin python'u ile, SDK klasorunden):
    lib/py3-windows-x86_64/python.exe -I <bu betik> <SDK klasoru> <Ren'Py'nin zip'i> <cikti zip>
"""
import sys, zipfile

sdk, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, sdk)
import renpy  # noqa: E402
import renpy.lexer as lexer  # noqa: E402

REN = "renpy/common/00layeredimage_ren.py"
RPY = "renpy/common/00layeredimage.rpy"
rpy_metin = lexer.ren_py_to_rpy(open(sdk + "/" + REN, encoding="utf-8").read(), REN)

with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
    ust = zi.infolist()[0].filename.split("/")[0] + "/"
    for info in zi.infolist():
        assert info.filename.startswith(ust), info.filename
        yeni = info.filename[len(ust):]
        if not yeni:
            continue
        ni = zipfile.ZipInfo(yeni, date_time=info.date_time)
        ni.external_attr = info.external_attr      # Mac/Linux calistirma izinleri
        ni.create_system = info.create_system
        ni.compress_type = zipfile.ZIP_DEFLATED
        ni.flag_bits |= 0x800                      # UTF-8 dosya adlari
        if yeni == REN:
            ni.filename = RPY
            zo.writestr(ni, rpy_metin.encode("utf-8"))
        elif info.is_dir():
            zo.writestr(ni, b"")
        else:
            with zi.open(info) as f:
                zo.writestr(ni, f.read())

with zipfile.ZipFile(dst) as z:
    bozuk = z.testzip()
    adlar = [i.filename for i in z.infolist()]
    assert bozuk is None, bozuk
    assert RPY in adlar and REN not in adlar
    print("tamam:", dst)
    print("kok:", sorted({a.split("/")[0] for a in adlar}))
