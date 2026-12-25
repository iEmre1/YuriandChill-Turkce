# discord.rpy — Discord'da "Yuri and Chill oynuyor" durumu (Rich Presence).
#
# Template'in Ayarlar ekranindaki "Discord RPC" bolumu (screens.rpy) bu dosyadaki
# `RPC` nesnesini kullanir: Bagli / Kapali durumu, Etkinlestir ve Yeniden Baglan.
# Template'in "Discord RPC Guide.pdf" belgesindeki arayuzle aynidir:
#     $ RPC.update(state="...")      sadece verilenleri degistirir
#     $ RPC.set(details="...")       hepsini verilenlerle degistirir
#
# KURULUM (bir kez):
#   1. https://discord.com/developers/applications -> New Application -> "Yuri and Chill"
#      (Discord'da gorunecek oyun adi bu uygulamanin adidir).
#   2. Application ID'yi kopyalayip asagidaki init blogundaki DISCORD_APP_ID'ye yapistirin.
#   3. Rich Presence -> Art Assets -> logo.png'yi "logo" adiyla yukleyin
#      (512x512 - 1024x1024 arasi olmali; mod_assets/logo.png 512x512).
#
# Discord kapaliysa, kurulu degilse ya da ID bos ise oyun etkilenmez; durum
# sadece gosterilmez.
#
# Krediler: pypresence (qwertyquerty, MIT) — game/python-packages/pypresence.
# Arayuz, template'in Lezalith'in RenPy-Discord-Presence'ini temel alan
# tasarimindan alinmistir: https://github.com/Lezalith/RenPy-Discord-Presence

default persistent.enable_discord = True

# Kayitli oyunla birlikte saklanan son durum (yukleme sonrasi geri getirmek icin).
default discord_durum = {}

init -5 python:
    import time

    # Discord Developer Portal'daki Application ID (tirnak icinde). Bos = kapali.
    DISCORD_APP_ID = "1585035354027855954"

    class DiscordRPC(NoRollback):

        def __init__(self, client_id):
            self.client_id = client_id
            self.rpc = None
            self.rpc_connected = False
            self.start_time = int(time.time())
            self.set_defaults()

        def set_defaults(self):
            self.props = {
                "details": "Ana menüde",
                "large_image": "logo",
                "large_text": "Yuri and Chill",
            }

        def _log(self, mesaj):
            print("[Discord RPC] " + mesaj)

        def connect(self):
            if renpy.mobile or not persistent.enable_discord or not self.client_id:
                return
            self.close()
            try:
                import pypresence
                self.rpc = pypresence.Presence(self.client_id)
                self.rpc.connect()
                self.rpc_connected = True
                self._log("Bağlandı.")
                self._push()
            except Exception as e:
                # Discord kapali / kurulu degil / gecersiz ID: sessizce devre disi.
                self._log("Bağlanamadı: %r" % (e,))
                self.rpc = None
                self.rpc_connected = False

        def close(self):
            if self.rpc is not None:
                try:
                    self.rpc.close()
                except Exception:
                    pass
            self.rpc = None
            self.rpc_connected = False

        def set_enabled(self, value):
            persistent.enable_discord = value
            if value:
                self.connect()
            else:
                self.close()
            renpy.restart_interaction()

        def _push(self):
            if not self.rpc_connected:
                return
            try:
                self.rpc.update(start=self.start_time, **self.props)
            except Exception as e:
                self._log("Güncellenemedi: %r" % (e,))
                self.close()

        def update(self, **props):
            self.props.update(props)
            store.discord_durum = dict(self.props)
            self._push()

        def set(self, **props):
            self.props = dict(props)
            store.discord_durum = dict(self.props)
            self._push()

    RPC = DiscordRPC(DISCORD_APP_ID)

    # Hikayenin hangi bolumunde hangi durumun gosterilecegi (etiket -> durum).
    # Sonlarin adi bilerek belirsiz tutuldu (arkadaslara spoiler olmasin).
    discord_etiket_durumlari = {
        "before_main_menu":     {"details": "Ana menüde", "state": None},
        "hikaye":               {"details": "1. Gün - Kulüp odası", "state": "Tavsiye arıyor"},
        "day1_natsuki_scene":   {"details": "1. Gün - Kulüp odası", "state": "Natsuki'yle konuşuyor"},
        "gun1_eve_donus":       {"details": "1. Gün - Eve dönüş", "state": "Kalemi düşünüyor"},
        "poem":                 {"details": "Şiir yazıyor", "state": None},
        "day2":                 {"details": "2. Gün - Kulüp odası", "state": "Yuri'yle yüzleşiyor"},
        "day2_accept":          {"details": "2. Gün - Kulüp odası", "state": "Davete evet dedi"},
        "day3_accept":          {"details": "3. Gün - Yuri'nin evi", "state": "Kalem koleksiyonu"},
        "day2_refuse":          {"details": "2. Gün", "state": "Eve kaçıyor"},
        "day2_natsuki_help":    {"details": "2. Gün", "state": "Natsuki'yle plan yapıyor"},
        "day3_natsuki":         {"details": "3. Gün", "state": "Kalem soruşturması"},
        "ending_sacma":         {"details": "1. Gün - Kulüp odası", "state": "Bir şeyler ters gidiyor"},
        "gizli_son":            {"details": "???", "state": None},
    }

    def discord_etiket_callback(label, abnormal):
        durum = discord_etiket_durumlari.get(label)
        if durum is None:
            return
        yeni = dict(RPC.props)
        for k, v in durum.items():
            if v is None:
                yeni.pop(k, None)
            else:
                yeni[k] = v
        RPC.set(**yeni)

    def discord_yukleme_sonrasi():
        if store.discord_durum:
            RPC.props = dict(store.discord_durum)
            RPC._push()

    config.label_callbacks.append(discord_etiket_callback)
    config.after_load_callbacks.append(discord_yukleme_sonrasi)
    config.start_callbacks.append(RPC.connect)
    config.quit_callbacks.append(RPC.close)
