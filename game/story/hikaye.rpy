label hikaye:

    stop music fadeout 2.0
    scene bg club_day
    with dissolve_scene_full

    play music t3
    "Yine sıradan bir kulüp günü."
    "Bugün planlanmış bir etkinliğimiz yok."
    "Yani herkes kendi saçmalığıyla uğraşıyor."
    "Ben de bu boşluktan faydalanıp içimde büyüyen gerçeği itiraf edeceğim."
    "Yuri'den hoşlanıyorum."
    "Evet, o uzun boylu, mor saçlı, kitap kokan, bazen insanın ruhunu delip geçen kızdan."
    "Bu konuda tavsiye almam lazım."
    "Ama kimden?"

    menu:
        "Önce kime danışsam?"

        "Sayori'ye git.":
            $ ch1_choice = "sayori"
            jump day1_sayori_first

        "Monika'ya git.":
            $ ch1_choice = "monika"
            jump day1_monika_first


label day1_sayori_first:

    mc "Selam, Sayori!"
    show sayori turned mb zorder 2 at t11
    s "A selam, [player]!"
    s "N'oldu?"
    show sayori ma
    mc "Şey... sana sormak istediğim bir şey var, birazcık kişisel."
    show sayori lup mf e2a
    show sayori at h11
    s "Ooo!"
    show sayori e1a mi
    s "Ne soracaksın?"
    show sayori md
    mc "Şey..."
    mc "Son zamanlarda kulüpte Yuri ile biraz fazla takıldığımı biliyorsun, değil mi?"
    show sayori turned mh e4a
    s "Tabii biliyorum."
    show sayori e1a
    s "Aynı odadayız ya hani."
    show sayori md
    mc "A..."
    mc "Doğru..."
    show sayori mh
    s "Ee?.."
    show sayori md
    mc "Uzun lafın kısası, Yuri'den hoşlanıyorum. O da burada yokken senden hızlıca tavsiye alayım dedim."
    show sayori n2 mi e2d b1b
    s "Seni doğru mu duydum?"
    show sayori mj
    mc "Evet?.."
    show sayori e2b mg
    s "Vay be... senin bu kadar... edebi zevklere sahip olduğunu bilmiyordum, [player]."
    show sayori md
    mc "O ne demek lan?"
    show sayori n1 e4a b1a mh
    s "Yok bir şey, boşver."
    s "Aşk sınır tanımaz nasılsa..."
    show sayori e1a md
    mc "Sayori, iyi misin? Haplarını aldın mı sen bugün?"
    show sayori tap n2 m4 e2 b2
    s "Gıcık~"
    s "Onları her gün almam gerekmiyor."
    show sayori m2
    s "..."
    show sayori m1 e1 b1
    s "En azından... kalemler bana öyle diyor."
    show sayori n1 m3 e4
    mc "Kalemler mi?"
    mc "Ne kalemi lan?"
    show sayori turned mh e4a
    show sayori at h11
    s "Hiç! Hiçbir şey!"
    show sayori e1a md
    mc "Peki..."
    mc "Ben kaçayım."
    mc "Bu konuşma beni rahatsız etmeye başladı."

    show sayori at thide
    hide sayori

    "Sayori ne boktan bahsediyordu az önce?"
    "Yuri der demez garipleşti."
    "Hem de 'kalemler' dedi. Ne alaka?"
    "Eee, kafası bir dünya olan biriyle konuşursan sonucu bu olur işte."
    "Gidip Monika'yla konuşacağım."
    "Onun kafası yerindedir herhalde. Herhalde."
    jump day1_monika_scene


label day1_monika_first:

    mc "Selam, Monika! Bir konuda tavsiyeni alabilir miyim?"
    show monika forward mb zorder 2 at t11
    m "A, tabii ki, [player]!"
    m "Ne konuda tavsiyeye ihtiyacın var?"
    show monika ma
    mc "Biraz kişisel bir konuda."
    mc "Doğrudan sana geldim çünkü... şey, diğerleri birazcık..."
    mc "Neyse, boşver."
    show monika lpoint e4b mb
    m "Pekâlâ, duyalım bakalım neymiş bu konu."
    show monika ma e1a
    mc "Şey... ben..."
    mc "... Yuri'den hoşlanıyorum..."
    show monika ldown me e2d b2a
    mc "Bunun için de tavsiye istiyorum işte."
    show monika n2 mg b1b
    m "A..."
    m "P-Peki."
    show monika e2b
    m "Aynen..."
    show monika md
    mc "Ne?"
    show monika lpoint n1 mh e1a b1f
    m "Ben, seni daha... basit zevkleri olan biri zannetmiştim."
    show monika md
    mc "Ne?"
    mc "Ne diyorsun amına koyayım?"
    mc "Yuri çok güzel ve akıllı bir kız."
    mc "Bunda garip olan ne?"
    show monika mi b1a
    m "Garip olan Yuri değil, [player]."
    show monika ldown md
    mc "Ne o zaman?"
    show monika mh e2b
    m "Şey..."
    show monika e2c
    m "{i}Şey...{/i}"
    show monika md
    mc "Şey ne?"
    mc "Sikeceğim ama söyle artık!"
    show monika mh e4a b3b
    m "Bak ne diyeceğim."
    m "Git de Natsuki'ye sor."
    show monika e1d b1e
    m "Onun... tecrübesi var."
    show monika md
    mc "Ne tür bir tecrübe?"
    show monika mh
    m "Git ona sor."
    show monika md
    mc "Ama-{nw}"
    show monika e4a mh
    show monika at f11
    m "Git."
    show monika md
    mc "Tamam... peki..."

    show monika at thide
    hide monika

    "Bunun da ne derdi şimdi?"
    "Natsuki'nin Yuri konusunda ne tecrübesi olabilir ki?"
    "Neyse, önce bir de Sayori'ye uğrayayım. Belki o daha normaldir."
    "Bu cümleyi kurduğuma bile inanamıyorum."
    jump day1_sayori_scene


label day1_monika_scene:

    mc "Selam, Monika! Bir konuda senin tavsiyeni alabilir miyim?"
    show monika forward mb zorder 2 at t11
    m "A, tabii ki, [player]!"
    m "Ne konuda tavsiyeye ihtiyacın var?"
    show monika ma
    mc "Biraz kişisel bir konuda."
    mc "İlk başta Sayori'ye sordum ama onun nasıl olduğunu biliyorsun."
    mc "Garip şeyler söyleyip durdu, ben de sana gelip sormanın daha iyi olduğunu düşündüm."
    show monika lpoint e4b mb
    m "Pekâlâ, duyalım bakalım neymiş bu konu."
    show monika ma e1a
    mc "Şey... ben..."
    mc "... Yuri'den hoşlanıyorum..."
    show monika ldown me e2d b2a
    mc "Bunun için de tavsiye istiyorum işte."
    show monika n2 mg b1b
    m "A..."
    m "P-Peki."
    show monika e2b
    m "Aynen..."
    show monika md
    mc "Ne?"
    show monika lpoint n1 mh e1a b1f
    m "Ben, seni daha... basit zevkleri olan biri zannetmiştim."
    show monika md
    mc "Ne?"
    mc "Ne diyorsun amına koyayım?"
    mc "Yuri çok güzel ve akıllı bir kız."
    mc "Bunda garip olan ne?"
    show monika mi b1a
    m "Garip olan Yuri değil, [player]."
    show monika ldown md
    mc "Ne o zaman?"
    show monika mh e2b
    m "Şey..."
    show monika e2c
    m "{i}Şey...{/i}"
    show monika md
    mc "Şey ne?"
    mc "Sikeceğim ama söyle artık!"
    show monika mh e4a b3b
    m "Bak ne diyeceğim."
    m "Git de Natsuki'ye sor."
    show monika e1d b1e
    m "Onun... tecrübesi var."
    show monika md
    mc "Ne tür bir tecrübe?"
    show monika mh
    m "Git ona sor."
    show monika md
    mc "Ama-{nw}"
    show monika e4a mh
    show monika at f11
    m "Git."
    show monika md
    mc "Tamam... peki..."

    show monika at thide
    hide monika

    "Bu ikisinin sorunu ne bugün amına koyayım?"
    "Daha önce hiç bu kadar garip davranmamışlardı."
    "Hem Sayori 'kalemler' diye sayıklıyor, hem Monika gizemli gizemli konuşuyor."
    "Neyse, gideyim de Natsuki'yle konuşayım o zaman."
    "Başka seçeneğim yok."
    jump day1_natsuki_scene


label day1_sayori_scene:

    mc "Selam, Sayori!"
    show sayori turned mb zorder 2 at t11
    s "A selam, [player]!"
    s "N'oldu?"
    show sayori ma
    mc "Şey... sana da sormak istiyorum. Biraz kişisel."
    show sayori lup mf e2a
    s "Yine mi kişisel şey?"
    show sayori e1a mi
    s "Tamam, sor bakalım."
    show sayori md
    mc "Yuri'den hoşlanıyorum. Tavsiyen var mı?"
    show sayori n2 mi e2d b1b
    s "Seni doğru mu duydum?"
    show sayori mj
    mc "Evet?.. Neden herkes aynı tepkiyi veriyor?"
    show sayori e2b mg
    s "Yok ya... ben sadece... şey..."
    show sayori md
    mc "Yine mi 'şey'?"
    show sayori n1 e4a b1a mh
    s "Dikkatli ol, [player]."
    show sayori e1a
    s "Yuri'nin... eşyalarına karşı biraz... nasıl desem..."
    show sayori mh
    s "Takıntılı."
    show sayori md
    mc "Eşyalarına mı? Ne eşyası?"
    show sayori tap n2 m4 e2 b2
    s "Boşver boşver!"
    s "Ben hiçbir şey demedim!"
    show sayori m2
    s "..."
    show sayori m1 e1 b1
    s "Kalemler de hiçbir şey demedi."
    show sayori n1 m3 e4
    mc "Yine kalemler amk. Ne kalemi?"
    show sayori turned mh e4a
    show sayori at h11
    s "Git Natsuki'ye sor bence!"
    s "Hadi bay!"
    show sayori ma

    show sayori at lhide
    hide sayori

    "Sayori neredeyse koşarak kaçtı."
    "Harika. Çok yardımcı oldun, Sayori."
    "Herkes kalem diyor, herkes garip davranıyor."
    "Gidip Natsuki'ye soracağım ve bu iş bugün bitecek."
    jump day1_natsuki_scene


label day1_natsuki_scene:

    if ch1_choice == "sayori":
        "Monika'nın garip tavsiyesinden sonra tek seçenek Natsuki kaldı."
    else:
        "Sayori'nin de garip davranmasından sonra tek seçenek Natsuki kaldı."

    "Natsuki dolapların yanında manga okuyordu. Yaklaştım."

    mc "Selam, Natsuki."
    show natsuki turned lhip mc zorder 2 at t11
    n "Ne var?"
    n "Kayıp bir şey mi arıyorsun? Suratın öyle."
    show natsuki ma
    mc "Yok, kayıp falan yok. Sadece sana bir şey soracağım."
    show natsuki mc
    n "Sor bakalım."
    show natsuki ma
    mc "Şey... Yuri'den hoşlanıyorum."
    mc "Monika sana sormamı söyledi. 'Tecrübesi var' dedi."
    show natsuki ldown rdown mh b1b
    n "Monika ne dedi?"
    show natsuki md
    mc "Yuri konusunda tecrüben olduğunu söyledi."
    mc "Ne tecrübesi bu? Bana yardım edebilir misin?"
    show natsuki mh e4a
    n "Ha..."
    n "Haa..."
    show natsuki e1a mb b1a
    n "Yani şey. Evet. Bir tecrübem var."
    show natsuki ma
    mc "Neymiş?"
    show natsuki mh e2b
    n "Bak. Yuri'yle ilgili bazı şeyler var."
    n "Özellikle de onun... şeyine karşı."
    show natsuki md
    mc "Şeyine mi? Neyine?"
    show natsuki mh e1a b1c
    n "Şey işte... o..."
    n "O lanet olası..."
    show natsuki md
    mc "Neye?"
    mc "Söylesene."
    show natsuki n4 e1c mb b1d
    show natsuki at h11
    n "Kalem takıntısına!"
    show natsuki mg e1a
    mc "Kalem mi? Kalem takıntısı mı?"
    show natsuki mh b1f
    n "Evet, kalem! O manyak kalemleri! Her yere sokuyor, her şeyi onunla yapıyor!"
    show natsuki md
    mc "Her yere mi sokuyor?"
    show natsuki n5 mh e1g b1e
    show natsuki at h11
    with vpunch
    n "BEN NE BİLİYİM AMK NEREYE SOKUYOR! BANA NİYE SORUYORSUN!"
    show natsuki md
    mc "Sakin ol lan, sen getirdin konuyu!"
    show natsuki mh e4a b1f
    n "Bak [player]. Ciddiyim."
    n "Yuri'nin kalemlerle arası... farklı."
    n "Tek bir kalem görsün, gözleri değişiyor."
    n "O kalemi alıyor, kokluyor, tutuyor, çeviriyor..."
    n "Sanki... sanki..."
    show natsuki md
    mc "Sanki ne?"
    show natsuki mh e2c b1d
    n "Sanki kalemle sevişiyor gibi oluyor, tamam mı?!"
    show natsuki md
    mc "..."
    mc "Ne?"
    show natsuki mh e1g
    show natsuki at h11
    n "DUYDUN İŞTE!"
    n "Geçen hafta benim en sevdiğim kalemimi aldı. 'Sadece bir dakika tutacağım' dedi."
    show natsuki e4a
    n "Bir saat geri getirmedi."
    n "Geri getirdiğinde kalemin üzerinde diş izi vardı. Ertesi gün yine aldı."
    show natsuki md
    mc "Diş izi mi?"
    show natsuki mh e1a b1f
    with vpunch
    n "DİŞ İZİ, [player]. DİŞ."
    n "KALEMDE."
    show natsuki md
    "Tam o sırada kapı açıldı."

    show natsuki at thide
    hide natsuki
    show yuri turned mf e1a b1a zorder 2 at t11

    y "A..."
    show yuri turned mk e1c b1b
    extend " selam..."
    show yuri mj
    mc "Yuri! Tam seni düşünüyorduk."
    show yuri e2d
    mc "Natsuki bana senin şeyinden bahsediyordu da..."
    show yuri lup rup ml
    y "Neyimden?"
    show yuri md
    mc "Hani şu... kalem tecrüben..."
    show yuri shy n4 m4 e2 b2
    show yuri at s11
    y "K-Kalem mi?"
    show yuri m1
    mc "Evet. Natsuki, senin kalemlerle aranın biraz... yoğun olduğunu söyledi."
    show yuri turned ml e1h b2b rup lup
    y "S-Sen... b-benim... kalemlerimle... olan-{nw}"
    show natsuki turned mh b1f e1g zorder 2 at t21
    show yuri turned ml e1h b2b rup lup zorder 2 at t22
    with vpunch
    n "O KALEMDEN BANA BAHSETME!"
    show natsuki md
    mc "İkiniz de manyak mısınız ya?"
    show natsuki mh e4a b1e
    n "O kalem normal bir kalem değildi, [player]!"
    n "O kalem... o kalem..."
    show natsuki n5 mg e1h b1f
    show natsuki at h21
    n "ÜZERİNDE İŞLENMİŞ EJDERHA VARDI!"
    show natsuki md
    show yuri turned mb e1b b2a
    y "Çok... güzel bir kalemdi..."
    show yuri ma
    show natsuki mh e1g
    show natsuki at h21
    n "SUS! SUS! ANLATMA!"
    show natsuki md
    show natsuki at titreme
    "Natsuki'nin yüzü kıpkırmızı oldu. Elleri titriyor."
    mc "Natsuki? İyi misin?"
    show natsuki n4 mh e4d b3b
    n "BEN... BEN İYİYİM..."
    n "SADECE O GÜNÜ HATIRLAMAK İSTEMİYORUM..."
    show natsuki md
    "Natsuki bir adım geriledi, gözleri boşluğa daldı."
    show natsuki n4 mh e4d b3b zorder 2 at faint(400)
    pause 2.5
    hide natsuki
    play sound fall
    "GÜM."
    show yuri e2a mj
    mc "A..."
    mc "Şey..."
    mc "Millet..."
    mc "Natsuki bayıldı."
    with vpunch
    mc "YİNE Mİ LAN?!"

    show yuri turned mh e1a b1a
    y "Ben... bir bez getireyim..."
    show yuri md
    mc "Sen niye bu kadar sakinsin?"
    show yuri turned mb e1b b2a
    y "Alıştım."
    show yuri ma
    mc "NEYE ALIŞTIN?"

    show yuri at thide
    hide yuri

    "Yuri sakince dolaptan bir bez aldı, Natsuki'nin alnına koydu."
    "Ben ise olduğum yerde dikilip hayatımı sorguladım."
    "Bu kulüpte herkes deli."
    "Ama en delisi belli ki benim. Çünkü hâlâ Yuri'den hoşlanıyorum."

    scene bg club_day
    with wipeleft_scene

    "Birkaç dakika sonra Natsuki ayıldı, kimseye bakmadan manga köşesine kaçtı."
    "Yuri de hiçbir şey olmamış gibi kitabını açtı."
    "Ben masama döndüm."
    "Çantamı açtım."
    "Kalemimi çıkaracaktım."

    "..."
    "Kalemim yok."
    "Çantamı karıştırdım."
    "Cüzdan, defter, silgi, bir paket cips kırıntısı... kalem yok."
    "Dün buradaydı."
    "Bu sabah da buradaydı."

    "Gözüm istemsizce Yuri'ye kaydı."
    "Yuri kitabını okuyordu. Yüzünde masum bir ifade vardı."
    "Ama önündeki kalemliğin içi... biraz fazla dolu görünmüyordu?"
    "Hayır, hayır. Paranoya yapıyorum."

    "Sonra masanın altına bir şey düştü."
    "Eğilip baktım."
    "Benim kalemimdi."
    "Üzerinde küçük bir kağıt bant vardı."
    "Bantta el yazısıyla şunlar yazıyordu:"
    show screen etiket_karti("[player]'ın kalemi\n1. gün - çok sıcak", aci=-2)
    "{i}\"[player]'ın kalemi - 1. gün - çok sıcak\"{/i}"

    with vpunch
    mc "NE?"
    hide screen etiket_karti
    "Kafamı kaldırdım."
    "Yuri bana bakıyordu."
    "Gülümsüyordu."
    "Kızardı."
    "Sonra hızla başını kitabına gömdü."

    "Ben... ben neyle karşı karşıyayım?"

    menu:
        "Ne yapsam?"

        "Yuri'ye kalemi sor.":
            jump gun1_kalemi_sor

        "Hiçbir şey söyleme. Kalemi cebine koy.":
            jump gun1_sessiz

        "\"Bu sadece bir kalem ya, sakin ol.\"":
            "Kalkıp Yuri'nin masasına yürüdüm."
            "Yuri kitabını indirdi. Gözleri büyüdü."
            jump ending_sacma


label gun1_kalemi_sor:

    "Kalemi alıp Yuri'nin masasına gittim."
    show yuri turned mb e1a b1a zorder 2 at t11
    y "E-Evet?"
    show yuri ma
    mc "Yuri, bu senin el yazın mı?"
    show yuri shy n4 m4 e2 b2
    y "B-Bilmiyorum... kalemler bazen... kendiliğinden etiketlenir."
    show yuri m1
    mc "Kalemler kendiliğinden etiketlenmez, Yuri."
    show yuri turned n2 mh e1h b2b rup lup
    y "Ama bu kalem... çok sıcaktı."
    y "Sadece... not aldım."
    show yuri e1a md
    mc "Neyin notunu?"
    show yuri shy n4 m4 e2 b3
    show yuri at h11
    y "H-HİÇBİR ŞEYİN!"
    show yuri m1
    "Yuri kitabını yüzüne kapattı."
    "Kitap ters tutuluyordu."

    show yuri at thide
    hide yuri

    "Kalemi cebime koydum ve masama döndüm."
    jump gun1_eve_donus


label gun1_sessiz:

    "Hiçbir şey söylemedim."
    "Kalemi sessizce cebime koydum."
    "Yuri'ye bakmadım."
    "Ama kulübün sonuna kadar ensemde bir bakışın yaktığını hissettim."
    "Bir ara arkamı döndüğümde Yuri hemen kitabına eğildi."
    "Kitap ters tutuluyordu."
    jump gun1_eve_donus


label gun1_eve_donus:

    stop music fadeout 2.0
    scene black
    with dissolve_scene_full

    scene bg residential_day
    with dissolve_scene_full
    play music t4

    "Eve yürürken kafamda tek bir düşünce vardı."
    "Bu kız ya çok tatlı ya da çok tehlikeli."
    "Muhtemelen ikisi de."
    "Ama dürüst olayım..."
    "Kalemin üzerindeki 'çok sıcak' notu beni biraz gururlandırmadı değil."
    "Neyim ben, kırtasiye malzemesi mi?"
    "Yine de gülümsedim."
    "Sonra kendime kızdım."
    "Sonra tekrar gülümsedim."
    "Sikik bir döngü."

    "Yarın kulüpte ne yapacağım?"
    "Yuri'ye açılmalı mıyım?"
    "Kaçmalı mıyım?"
    "Natsuki'den yardım mı istemeliyim?"
    "Bilmiyorum."
    "Ama yarın her şey netleşecek."

    call gun_sonu_siir(0)
    jump day2


label day2:

    scene bg club_day
    with dissolve_scene_full
    play music t3

    "İkinci gün."

    call siir_tepkisi(0)

    "Sonra gözlerim Yuri'yi aradı."
    "Her zamanki köşesinde oturuyordu."
    "Elinde bir kalem vardı."
    "Kalemi parmaklarının arasında yavaşça çeviriyor, ucuna bakıp hafifçe gülümsüyordu."
    "O kalem... o benim kalemimdi."
    "Dün cebime koymuştum."
    "Bu sabah cebimde değildi."

    "Derin bir nefes aldım."
    "Bugün ya bu işi çözeceğim ya da bu kulüpten sağ çıkamayacağım."

    show yuri turned mb e1a b1a zorder 2 at t11
    y "A, [player]. Günaydın."
    show yuri ma
    mc "Günaydın, Yuri."
    mc "Şey... dün masamdan bir kalem kayboldu da."
    show yuri turned mk e1c b2a
    y "Öyle mi?"
    show yuri mj
    mc "Evet. Üstelik üzerinde benim adımın yazdığı bir bant vardı."
    show yuri shy n4 m4 e2 b2
    y "N-Ne garip bir tesadüf..."
    show yuri m1
    mc "Yuri."
    mc "O kalem sende."
    show yuri turned n2 mh e1h b2b rup lup
    y "Ben... ben sadece..."
    show yuri e2c
    y "Ona bakıyordum."
    show yuri e1a md
    mc "Diş izlerine bakıyordun yani."
    show yuri shy n4 m4 e2 b3
    show yuri at h11
    y "O-O BENİM DEĞİLDİ!"
    show yuri m1
    mc "Üzerinde 'çok sıcak' yazıyordu, Yuri."
    mc "KALEMİN ÜZERİNDE."
    show yuri turned n2 mb e1b b2a
    y "..."
    y "Yalan söylemeyeceğim, [player]."
    show yuri e1a ma
    mc "Tamam, dinliyorum."
    show yuri turned mh e4a b2a
    y "Benim... özel bir koleksiyonum var."
    show yuri md
    mc "Kalem koleksiyonu mu?"
    show yuri turned mb e1d b2a
    y "Sadece kalem değil."
    y "Anlamı olan kalemler."
    y "Her birinin bir hikayesi var."
    y "Bazıları uzun, bazıları kalın, bazıları... çok özel."
    show yuri ma
    mc "Bu cümleleri bilerek mi kuruyorsun?"
    show yuri shy n4 m4 e2 b2
    y "N-Ne demek istiyorsun?"
    show yuri m1
    mc "Hiç. Devam et."
    show yuri turned mh e1a b1a
    y "Şey... eğer istersen..."
    y "Yarın okuldan sonra sana koleksiyonumu gösterebilirim."
    show yuri e2b mb b2a
    show yuri at yaklas
    y "Evde. Sadece ikimiz."
    y "Sana... en özel parçalarımı gösteririm."
    show yuri ma
    "Yuri bunu söylerken ses tonu bir tık düşmüştü."
    "Gözleri parladı."
    "Benim ise omurgamdan aşağı garip bir elektrik aktı."
    "Ve evet, vücudumun geri kalanı da bu elektriğe gereğinden fazla hızlı cevap verdi."
    "Harika. Şimdi hem korkuyorum hem de utanıyorum."

    "Bu bir davet miydi?"
    "Yoksa bir tehdit mi?"
    "Neden ikisi gibi hissettiriyor?"

    show yuri at t11

    menu:
        "Ne yapacağım?"

        "Kabul et. Koleksiyonu gör. (Ne olursa olsun.)":
            jump day2_accept

        "Reddet. Bu iş fazla garip.":
            jump day2_refuse

        "Önce Natsuki'den yardım iste.":
            jump day2_natsuki_help


label day2_accept:

    mc "Peki."
    mc "Gelirim."
    show yuri turned n3 mb e1d b2a
    show yuri at h11
    y "Gerçekten mi?"
    show yuri ma
    mc "Evet. Ama sadece kalemlerini görmek için."
    show yuri turned mb e2a b1a
    y "Tabii. Tabii ki. Sadece kalemler."
    show yuri ma
    "Yuri'nin gülümsemesi normalden bir milim daha genişti."
    "İçgüdülerim kaçmamı söylüyordu."
    "Ama merakım ve... başka bir şey... daha yüksek sesle bağırıyordu."

    show yuri at thide
    hide yuri

    "Günün geri kalanı nasıl geçti, hatırlamıyorum."
    "Tek düşünebildiğim şey yarındı."

    call gun_sonu_siir(2)
    jump day3_accept


label day3_accept:

    scene bg club_day
    with dissolve_scene_full
    play music t3

    "Üçüncü gün."

    call siir_tepkisi(2)

    "Bütün gün Yuri'yle göz göze gelmemeye çalıştım."
    "Başaramadım."
    "Her baktığımda o da bana bakıyordu."
    "Ve her seferinde elindeki kalemi biraz daha sıkı tutuyordu."

    show yuri turned mb e1a b1a zorder 2 at t11
    y "Unutmadın, değil mi?"
    show yuri ma
    mc "Neyi?"
    show yuri turned mh e4a b2a
    y "Bugün. Okuldan sonra. Koleksiyon."
    show yuri md
    mc "Unutmadım."
    show yuri turned mb e2a b1a
    y "Güzel."
    y "Hazırlık yaptım."
    show yuri ma
    mc "Ne hazırlığı?"
    show yuri shy n4 m4 e2 b2
    y "S-Sürpriz."
    show yuri m1
    "Bu kelime hiç hoşuma gitmedi."

    show yuri at thide
    hide yuri

    stop music fadeout 2.0
    scene bg residential_day
    with wipeleft_scene
    play music t6

    "Okuldan sonra Yuri'nin evine gittik."
    "Yol boyunca Yuri heyecanla konuştu."
    "Hangi kalemin hangi yıl üretildiğini, mürekkep akışının neden önemli olduğunu, tutuş açısının insan ruhunu nasıl yansıttığını anlattı."
    "Normalde bu kadar kalem muhabbeti insanı sıkar."
    "Ama Yuri anlatınca garip bir şekilde etkileniyordum."
    "Ya da azıyordum. İkisi arasındaki çizgi şu an çok inceydi."

    scene bg yuri_ev_gunduz
    with wipeleft_scene
    pause 1.5

    scene bg living_room
    with dissolve_scene_full

    show yuri turned casual mb e1a b1a zorder 2 at t11
    y "Hoş geldin."
    y "Lütfen otur."
    show yuri ma
    mc "Teşekkürler."
    "Oturma odası şaşırtıcı derecede normaldi."
    "Kitaplıklar, temiz bir masa, hafif vanilya kokusu."
    "Hiçbir yerde kan, bıçak ya da garip bir tapınak yoktu."
    "Rahatladım. Biraz."

    show yuri turned casual mh e1a b1a
    y "Hazır mısın?"
    show yuri md
    mc "Koleksiyon için mi?"
    show yuri turned casual mb e2a b2a
    y "Evet."
    y "Gözlerini kapat."
    show yuri ma
    mc "Ne? Neden?"
    show yuri turned casual mh e4a b2a
    y "Sürpriz."
    show yuri md
    mc "Yuri, gözümü kapatırsan beni öldürmeyeceğine dair söz ver."
    show yuri turned casual mb e1b b2a
    y "Öldürmeyeceğim."
    y "Sadece birazcık... heyecanlandıracağım."
    show yuri ma
    with vpunch
    mc "BU DA DAHA İYİ BİR CÜMLE DEĞİLDİ."

    "Ama yine de gözlerimi kapattım."
    "Çünkü ben aptalım."

    show yuri at thide
    hide yuri
    scene black
    with close_eyes

    "Ayak sesleri duydum."
    "Bir çekmece açıldı."
    "Metal şıngırtıları."
    "Bir şeyler yuvarlandı."
    "Yuri'nin nefes alışverişi hızlandı."
    "Bu sesler hiç iyi değildi."

    y "Tamam..."
    y "Açabilirsin."

    scene bg living_room_kalem
    with open_eyes
    play music tnatsuki

    "Gözlerimi açtım."
    "Masada... yüzlerce kalem vardı."
    with vpunch
    "Yüzlerce."
    "Mavi, siyah, kırmızı, tükenmez, kurşun, jel, fosforlu."
    "Her birinin üzerinde küçük bir etiket vardı."
    "Etiketleri okudum."

    scene cg kalem_yakin
    with dissolve

    show screen etiket_karti("[player] - kulüp odası\ntitrek tuttu, 9/10", aci=-2)
    "Bir tanesinde: {i}'[player] - kulüp odası - titrek tuttu, 9/10'{/i}"
    show screen etiket_karti("Monika - başkan masası\nsoğuk ama sağlam", aci=2)
    "Diğerinde: {i}'Monika - başkan masası - soğuk ama sağlam'{/i}"
    show screen etiket_karti("Bilinmeyen çocuk - koridor\nçok kısa ama iş görür", aci=-1)
    "Bir diğerinde: {i}'Bilinmeyen çocuk - koridor - çok kısa ama iş görür'{/i}"
    hide screen etiket_karti

    scene bg living_room_kalem
    with dissolve

    mc "Yuri..."
    mc "Bu ne?"
    show yuri turned casual mb e1d b2a zorder 2 at t11
    y "Koleksiyonum."
    show yuri ma
    mc "Bu hastalık lan."
    show yuri turned casual mh e4a b2a
    y "Buna sanat de."
    show yuri md
    mc "Sanat falan değil, sen hırsızsın!"
    show yuri turned casual mb e1a b2a
    y "Hırsız demek ağır oldu."
    y "Ben... kalemlerin ruhunu topluyorum."
    show yuri ma
    mc "Ruhunu mu? Onlar plastik!"
    show yuri turned casual mh e1b b2a
    y "Plastik olan sadece dışı, [player]."
    y "Önemli olan nasıl tuttuğun."
    y "Nasıl yazdığın."
    y "Nasıl bastırdığın."
    show yuri md
    show yuri at yaklas
    "Yuri bir kalemi eline aldı ve yavaşça döndürdü."
    "Bunu yaparken gözlerini benden ayırmadı."
    "Neden bu kadar... şeydi?"
    "Neden terliyordum?"
    "Neden pantolonum bu konuşmadan rahatsız olacak kadar dar hissediyordu?"

    show yuri turned casual mb e2a b2c
    y "Senin kalemin koleksiyonumun en özel parçası oldu."
    y "Çünkü onu sen tuttun."
    show yuri ma
    mc "Yuri, bu cümlelerin hepsi çok yanlış yerlere gidiyor."
    show yuri shy casual n4 m4 e2 b2
    show yuri at h11
    y "A-Anlamadım?"
    show yuri m1
    mc "Yok... yok bir şey."
    "Anladın. Çok iyi anladın."

    "O sırada masanın üzerindeki kalemlerden biri gözüme çarptı."
    "Kocaman, pembe, üzerinde küçük bir kalp çıkartması olan bir kalem."
    "Bunun kime ait olduğunu tahmin etmek zor değildi."

    mc "Bu... bu Natsuki'nin mi?"
    show yuri turned casual n2 mh e1h b2b
    y "Ondan bahsetme."
    show yuri md
    mc "Demek Natsuki'nin travması buydu."
    mc "Sen onun kalemini çaldın!"
    show yuri turned casual mh e4d b3b
    show yuri at h11
    y "Çalmadım!"
    y "Ödünç aldım!"
    y "Sadece... geri vermeyi unuttum."
    show yuri md
    mc "Bir hafta boyunca mı unuttun?"
    show yuri turned casual mk e2c b2a
    y "Zaman göreceli bir kavramdır, [player]."
    show yuri mj
    mc "Einstein'ı karıştırma bu sape sap işine."

    "Yuri iç çekti. Sonra masadaki kalemlerin arasından benimkini buldu."
    "Ucu hafifçe çiğnenmişti. Etiket hâlâ üstündeydi."
    "Kalemi bana uzattı."

    show yuri turned casual mh e1a b2a
    y "Bak... biliyorum, garip görünüyor."
    y "Ama ben insanlara doğrudan yaklaşmakta kötüyüm."
    y "Birinden hoşlanınca... ona ait bir şey istiyorum."
    y "Saçma. Biliyorum."
    show yuri e4a md
    y "Senin kalemini aldığımda... sanki sana biraz daha yakınmışım gibi hissettim."
    show yuri md

    "O an odadaki bütün gariplik biraz sustu."
    "Yuri sadece utangaç, tuhaf, fazla yoğun bir kızdı."
    "Ve ben de bu kıza çıkma teklifi etmek için bütün kulübü ayağa kaldırmıştım."
    "Hangimiz daha az manyaktık, emin değildim."

    menu:
        "Ne yapacağım?"

        "Kendi kalemini Yuri'ye hediye et.":
            jump ending_koleksiyon_iyi

        "Kalemi geri al ve olanları sindirmeye çalış.":
            jump ending_koleksiyon_notr
label ending_koleksiyon_iyi:

    mc "Al."
    show yuri turned casual me e1a b1b
    y "Ne?"
    show yuri md
    mc "Kalem sende kalsın."
    mc "Ama bir şartla."
    show yuri turned casual mh e2a b2a
    y "Şartın ne?"
    show yuri md
    mc "Bir daha çalmayacaksın."
    mc "İstediğin kalemi gelip benden isteyeceksin."
    mc "Hem... belki birlikte yeni kalemler de alırız."
    show yuri turned casual n3 mb e1d b2c
    show yuri at h11
    y "Bu... bu bir randevu teklifi mi?"
    show yuri ma
    mc "Eğer kırtasiye dükkanına randevu diyorsan, evet."
    show yuri turned casual mb e1b b2a
    y "Benim için dünya üzerindeki en romantik yer orası."
    show yuri ma
    mc "Biliyorum. Biraz endişe verici ama biliyorum."
    show yuri shy casual n4 m4 e2 b2
    y "Teşekkür ederim, [player]."
    y "Onu... çok iyi tutacağım."
    show yuri m1
    mc "Lütfen o cümleyi daha normal bir tonda söyle."
    show yuri turned casual mb e1d b2a
    y "Hayır."
    show yuri ma
    show yuri at d11
    "Yuri kalemi göğsüne bastırdı, gözleri kapalı, mutlu bir ifadeyle."
    "Kesinlikle garipti."
    "Ama içten olduğu kesindi."

    show yuri turned casual mh e1a b1a
    y "Bu arada..."
    show yuri md
    mc "Bu arada ne?"
    show yuri turned casual mb e2a b2c
    y "Koleksiyonumda sadece çalınmış kalemler yok."
    y "Bazılarını... özel günler için saklıyorum."
    show yuri ma
    mc "Özel gün derken?"
    show yuri shy casual n4 m4 e2 b3
    y "Ş-Şey... uzun geceler için. İlham geldiğinde. Çok... yoğun yazma seansları için."
    show yuri m1
    mc "Yuri."
    mc "Hâlâ normal konuşmuyorsun."
    show yuri turned casual n2 mh e1h b2b rup lup
    show yuri at h11
    y "Ben normal konuşuyorum!"
    y "Senin kafan kirli!"
    show yuri md
    with vpunch
    mc "KAFAM KİRLİ OLAN BEN DEĞİLİM, 'UZUN GECELER İÇİN KALEM' DİYEN SENSİN!"
    show yuri turned casual mb e1b b2a
    y "...Haklı olabilirsin."
    show yuri ma

    "İkimiz de güldük."
    "Garipti. Rahatsız ediciydi. Biraz da azdırıcıydı."
    "Ben terapiye gitmeliyim."

    scene bg living_room_kalem
    with wipeleft_scene

    "O akşam Yuri'yle masaya oturduk."
    "O bana en sevdiği şiir kitaplarını gösterdi."
    "Ben de ona neden hâlâ kurşun kalem kullandığımı anlattım."
    "Bir ara kalemi elinden aldı, parmaklarımın üstünden geçirdi."
    "Bunu bilerek yapıp yapmadığını hâlâ bilmiyorum."
    "Ama beynim yaklaşık üç saniye boyunca mavi ekran verdi."

    show yuri turned casual mb e1a b1a zorder 2 at t11
    y "Biliyor musun, [player]..."
    y "Belki de kalem toplamayı bırakırım."
    show yuri ma
    mc "Gerçekten mi?"
    show yuri turned casual mb e2a b2a
    y "Evet."
    y "Artık tek bir tane yeter."
    show yuri ma
    mc "Hangisi?"
    show yuri turned casual mb e1d b2c
    y "Senin bana verdiğin."
    show yuri ma

    "Tam o anda telefonuma bir bildirim geldi."
    "Natsuki yazmıştı:"
    "{i}\"Yuri'nin evindeysen DİKKAT ET. Kalemlerine güvenme. ÖZELLİKLE pembe olana. O kalem... o kalem masum değil.\"{/i}"

    "Telefona bakıp gülümseyerek Yuri'ye döndüm."
    "Yuri masum masum gülümsüyordu."
    "Masadaki pembe kalem ortadan kaybolmuştu."
    "Sormamaya karar verdim."

    # Siir etkisi: Yuri iki siiri de begendiyse
    if poemwinner.get(0) == "yuri" and poemwinner.get(2) == "yuri":
        show yuri turned casual mh e1a b1a
        y "Bir şey daha..."
        show yuri ma
        "Yuri masanın çekmecesinden iki katlanmış kâğıt çıkardı."
        "Benim şiirlerimdi. İkisi de."
        "İkisinin de köşesine küçük bir etiket yapıştırılmıştı."
        show screen etiket_karti("[player]'ın şiirleri\n1. ve 2. gün - saklanacak", aci=-2, x=1000)
        show yuri turned casual mb e1d b2a
        y "Bunları da koleksiyona ekledim."
        show yuri ma
        hide screen etiket_karti
        mc "Şiirlerimi de mi topluyorsun?"
        show yuri shy casual n4 m4 e2 b2
        y "S-Sadece senin yazdıklarını."
        show yuri m1
        "Bu, o akşam duyduğum en romantik ve en korkutucu cümleydi."

    "Bazı sırlar kalemle yazılmaz."

    $ son_kaydet("iyi")
    return


label ending_koleksiyon_notr:

    mc "Bak, Yuri..."
    mc "Bu gerçekten çok garip."
    mc "Yani... hoş garip mi, korkunç garip mi emin değilim."
    show yuri turned casual mh e4d b2c
    y "Anlıyorum..."
    show yuri md
    mc "Kalemimi geri alacağım."
    mc "Ve bunu... sindirmeye çalışacağım."
    show yuri turned casual mk e2c b2a
    y "Peki."
    show yuri mj
    "Kalemi elinden aldım. Yuri parmaklarını yavaşça çekti."
    "Sanki kalemden değil, benden kopuyormuş gibiydi."
    "Bu kız dramatik bakış konusunda dünya şampiyonu."

    show yuri turned casual mh e1a b2b
    y "En azından... gördüğün için teşekkür ederim."
    y "Bunu kimseyle paylaşmamıştım."
    show yuri md
    mc "Neden şaşırmadım acaba?"
    show yuri turned casual mb e1b b2a
    y "Bir daha çalmam."
    y "Muhtemelen."
    show yuri ma
    with vpunch
    mc "MUHTEMELEN Mİ?"
    show yuri shy casual n4 m4 e2 b2
    show yuri at h11
    y "Alışkanlıklar zor değişiyor, [player]!"
    show yuri m1

    "Dönüp kapıya yöneldim."
    "Tam çıkacaktım ki Yuri arkamdan seslendi."

    show yuri turned casual mh e2a b2c
    y "Ama... son bir şey."
    show yuri md
    mc "Ne?"
    show yuri turned casual mb e1b b2a
    y "Kalemi geri alacaksın, tamam."
    y "Ama en azından... nasıl tutulduğunu görmeden gitme."
    show yuri ma
    mc "Ne demek 'nasıl tutulduğunu görmeden'?"
    show yuri turned casual mb e2a b2c
    y "Yakından bak."
    show yuri ma

    "Yaklaştım. Çok yaklaştım."
    "Bu bir hataydı."

    show yuri notr fa:
        subpixel True
        linear 0.6 zoom 1.4 yoffset 233
    with Fade(0.4, 0.2, 0.5)
    "Yuri kalemi parmaklarının arasında yavaşça çevirdi."
    "Gözlerini gözlerimden ayırmıyordu."
    mc "Y-Yuri?"
    show yuri notr fb:
        subpixel True
        linear 0.4 zoom 1.6 yoffset 347
    y "Gördün mü?"
    y "Baskı burada önemli."
    y "Çok sert değil... ama gevşek de değil."
    show yuri notr fx:
        subpixel True
        zoom 1.6 yoffset 347
        block:
            ease 0.7 zoom 1.65 yoffset 385
            ease 0.7 zoom 1.55 yoffset 308
            repeat
    "Kalem parmaklarının arasında ileri geri hareket ediyordu."
    "Ben terliyordum."
    "Neden terliyordum?"
    mc "Yuri, bu... bu çok yanlış bir şey gibi hissettiriyor."
    y "Yanlış mı?"
    y "Ama kalemin titriyor, [player]."
    mc "O benim elim!"
    y "Fark eder mi?"

    "Cevabım yoktu."
    "Çünkü beynim o anda odadan çıkmıştı."

    show yuri notr yan f2e:
        subpixel True
        zoom 1.6 yoffset 347
        block:
            ease 0.35 zoom 1.7 yoffset 424
            ease 0.35 zoom 1.55 yoffset 308
            repeat
    with Fade(0.15, 0.05, 0.2)
    "Yuri biraz daha yaklaştı."
    "Kalemin ucu dudaklarına değdi."
    "Yapma."
    "Yapma yapma yapma."
    "Yaptı."

    show white zorder 4:
        alpha 0.0
        ease 0.15 alpha 0.8
        ease 0.25 alpha 0.0
        0.1
        ease 0.15 alpha 0.9
        ease 0.4 alpha 0.0

    mc "AAAAAAAAA-"
    show goz_kapagi zorder 50 at goz_kapan
    pause 0.8
    stop music fadeout 1.0
    scene black
    with dissolve_scene_full

    "..."
    "O geceden sonrasını hatırlamıyorum."
    "Sadece mürekkep kokusu."
    "Ve Yuri'nin gülümsemesi."

    scene black
    with dissolve_scene_full

    "Ertesi sabah."

    "Morgcu 1" "\"Bu kadar sabah sabah kalem yaralanması mı?\""
    "Morgcu 2" "\"Rapor öyle diyor. Kurbanın adı [player].\""
    "Morgcu 1" "\"Ölüm nedeni?\""
    "Morgcu 2" "\"Resmi olarak şok. Gayri resmi olarak... ben yazmak istemiyorum bunu.\""
    "Morgcu 1" "\"Oku.\""
    "Morgcu 2" "\"'Kurbanın üzerinde yoğun mürekkep kalıntısı, iki farklı diş izi ve bir adet... aşırı sevgi görmüş tükenmez kalem bulundu.'\""
    "Morgcu 1" "\"...\""
    "Morgcu 1" "\"Cesedin yanında neden üç koli kalem var?\""
    "Morgcu 2" "\"Kapıda mor saçlı bir kız bıraktı. 'Bunlar onunla gömülsün' dedi.\""
    "Morgcu 1" "\"Not var mı?\""
    "Morgcu 2" "\"Var.\""
    show screen etiket_karti("Söz verdim, iade ettim.\n- Yuri", aci=-2)
    "Morgcu 2" "\"'Söz verdim, iade ettim. - Yuri'\""
    "Morgcu 1" "\"Ben bu mesleği bırakıyorum.\""
    hide screen etiket_karti

    window hide
    pause 3.0

    $ son_kaydet("notr")
    return


label day2_refuse:

    mc "Yuri, kusura bakma ama..."
    mc "Bu biraz fazla garip."
    mc "Koleksiyon falan... ben evde kalayım."
    show yuri turned n2 mh e4d b2c zorder 2 at t11
    y "A..."
    y "Anlıyorum."
    show yuri e2c md
    mc "Yani seni kırmak istemiyorum ama dün olanlardan sonra-"
    show yuri turned mh e1a b2b
    y "Hayır, hayır. Haklısın."
    y "Ben... bazen fazla ileri gidiyorum."
    show yuri e4a md
    show yuri at s11
    "Yuri gülümsemeye çalıştı ama gözleri başka yere bakıyordu."
    "Bir an için vicdanım sikti."
    "Ama içgüdüm hâlâ 'kaç' diyordu."

    show yuri at thide
    hide yuri

    "Kulüpten erken çıktım."
    show siluet yuri_soluk zorder 2 at t11
    with dissolve
    "Arkamdan Yuri'nin sesini duydum."
    "Çok kısık bir şeyler mırıldanıyordu."
    "Sadece tek bir kelime seçebildim: 'Yazık.'"
    hide siluet
    with dissolve

    stop music fadeout 2.0
    scene bg residential_day
    with wipeleft_scene
    play music t7g

    "Eve giderken içim rahat değildi."
    "Belki de abarttım."
    "Belki de sadece kalemlerini gösterecekti."
    "Belki de ben korkağın tekiyim."
    "Belki de bu modun yazarı bana iyi bir son yazmayacaktı."

    scene bg bedroom
    with dissolve_scene_full

    "Odamda sırt çantamı bıraktım."
    "Masamın çekmecesini açtım."
    "Bir kalem alacaktım."

    "Çekmece boştu."
    "Tüm kalemlerim gitmişti."

    "Masa lambamın altına baktım. Yok."
    "Kitaplığın arkasına baktım. Yok."
    "Yatağın altına baktım."

    "Orada tek bir şey vardı."
    show kalem_el zorder 3
    with dissolve
    "Bir kalem."
    "Üzerinde bant."
    "Bantta yazıyordu:"
    show screen etiket_karti("Kaçtın ama\nkalemlerin kaçamadı.", aci=-3)
    "{i}\"Kaçtın ama kalemlerin kaçamadı.\"{/i}"

    with vpunch
    mc "HASİKTİR."

    hide screen etiket_karti
    hide kalem_el
    with hpunch
    "Telefonum titredi."
    "Bilinmeyen bir numaradan mesaj:"
    "{i}\"Kalemlerin güvende. Sen de güvende ol. Şimdilik.\"{/i}"

    "Ekrana bakakaldım."
    "Sonra pencereme baktım."

    scene bg gece_sokak
    with dissolve
    show siluet yuri_siyah at cati_siluet

    "Karşı binanın çatısında bir siluet var mıydı emin olamadım."
    "Ama sanki mor bir saç parıltısı gördüm."
    hide siluet
    with dissolve

    stop music fadeout 2.0
    scene black
    with dissolve_scene_full

    play music t7g

    "Ertesi gün okulda Yuri hiç gelmedi."
    "Bir daha da gelmedi."
    "Ama her sabah evimde bir kalem eksik oluyordu."
    "Her gece de yastığımın altına etiketli yeni bir kalem bırakılıyordu."

    "Bu böyle aylarca sürdü."
    "Polise gittim."
    "Polis güldü."
    "Bir adam 'kalemlerim çalınıyor' diye şikayetçi olunca pek ciddiye almıyorlar."

    "Sonunda teslim oldum."
    "Artık kalem kullanmıyorum."
    "Sadece tükenmez."
    "Onları sevmiyor."
    "Sanırım."

    scene bg kirtasiye
    with dissolve_scene_full

    "Bir kırtasiye dükkânında, aylar sonra bir akşam."

    "Kırtasiyeci 1" "\"Abi bu ay üçüncü koli tükenmez kalem siparişi geldi.\""
    "Kırtasiyeci 2" "\"Kim alıyor lan bunları?\""
    "Kırtasiyeci 1" "\"Bilmiyorum. Adres hep aynı. Kapıya bırak diyor, para zarfta.\""
    "Kırtasiyeci 2" "\"Kaç kalem gitti şimdi toplam?\""
    "Kırtasiyeci 1" "\"Valla ben saymayı bıraktım... üç bin falan vardır.\""
    "Kırtasiyeci 2" "\"Üç bin kalemle ne yapıyorsun amk?\""
    "Kırtasiyeci 1" "\"Sorma. Geçen gün kapıda mor saçlı bir kız gördüm.\""
    "Kırtasiyeci 1" "\"Elinde tek bir kalem vardı. Ona bakıp ağlıyordu.\""
    "Kırtasiyeci 2" "\"Neden?\""
    "Kırtasiyeci 1" "\"'Beni terk etti ama ucu hâlâ sıcak' dedi.\""
    "Kırtasiyeci 2" "\"...\""
    "Kırtasiyeci 2" "\"Ben bu dükkânı devrediyorum.\""

    window hide
    pause 2.0

    $ son_kaydet("takip")
    return

label day2_natsuki_help:

    mc "Bak Yuri, çok ilgimi çekti ama..."
    mc "Bir düşüneyim, tamam mı?"
    show yuri turned mh e2a b2a zorder 2 at t11
    y "Tabii."
    y "Acele etme."
    y "Kalemler bir yere gitmiyor."
    show yuri ma
    mc "Bu cümle normalde rahatlatıcı olmalıydı ama olmadı."
    show yuri turned mb e1b b2a
    y "Yarın akşama kadar beklerim."
    show yuri ma

    show yuri at thide
    hide yuri

    "Yuri gülümsedi ve uzaklaştı."
    "Ben hemen Natsuki'yi buldum."
    "Bu işin içinde bir tek o Yuri'nin kalem sapıklığını biliyordu."

    show natsuki turned lhip mh b1c zorder 2 at t11
    n "Ne var yine?"
    show natsuki md
    mc "Natsuki. Yardımına ihtiyacım var."
    mc "Yuri beni evine davet etti. Koleksiyonunu gösterecekmiş."
    show natsuki n5 mg e1h b1f
    show natsuki at h11
    with vpunch
    n "KOLEKSİYON MU?"
    show natsuki mh e1g
    n "OLMAZ. GİTME."
    n "HAYIR. KESİNLİKLE HAYIR."
    show natsuki md
    mc "Sakin ol!"
    show natsuki mh e4a b1f
    n "Sakin olamam! Ben o koleksiyonu gördüm!"
    n "O bir kalem koleksiyonu değil! O bir suç mahalli!"
    show natsuki md
    mc "Abartıyor musun?"
    show natsuki mh e1a b1f
    n "Abartmıyorum! Pembe kalemimi geri almak için iki gün psikolojik savaş verdim!"
    show natsuki md
    mc "Tamam tamam. O zaman yardım et."
    mc "Birlikte gidelim. Ya da en azından bir plan yapalım."
    show natsuki ldown rdown mh b1b
    n "Birlikte mi gideceğiz?"
    show natsuki md
    mc "Evet. Desteğe ihtiyacım var."
    show natsuki mc b1a e1a
    n "Hıh. Ben senin için değil, pembe kalemim için geliyorum."
    show natsuki ma
    mc "Tabii tabii."
    show natsuki mc e1d
    n "Ciddiyim!"
    show natsuki ma
    mc "Tamam, pembe kalemin için."
    "Natsuki kızardı."

    show natsuki at thide
    hide natsuki

    "Planımız basitti: yarın akşam Yuri'nin evine birlikte gidecektik."
    "Natsuki konuşacak, ben delil toplayacaktım."
    "Ne delili olduğunu ikimiz de bilmiyorduk."

    call gun_sonu_siir(2)
    jump day3_natsuki


label day3_natsuki:

    scene bg club_day
    with dissolve_scene_full
    play music t3

    "Üçüncü gün."

    call siir_tepkisi(2)

    "Bütün gün Natsuki'yle gizli gizli bakıştık."
    "Yuri bunu fark etti."

    show yuri turned mk e1c b2a zorder 2 at t11
    y "Sen ve Natsuki... bugün çok yakınsınız."
    show yuri mj
    mc "Ödev yapıyoruz."
    show yuri turned mh e4d b2c
    y "Hangi ödev?"
    show yuri md
    mc "...Edebiyat."
    show yuri turned mb e1b b2a
    y "Akşam gelecek misin?"
    show yuri ma
    mc "Geleceğim."
    "Yalnız gelmeyeceğimi söylemedim."

    show yuri at thide
    hide yuri

    stop music fadeout 2.0
    scene bg yuri_ev_aksam
    with wipeleft_scene
    play music t4

    "Akşam Yuri'nin evinin önünde buluştuk."
    "Natsuki yanında boş bir sırt çantası getirmişti."

    show natsuki turned casual lhip mh b1c zorder 2 at t11
    n "Bu çanta delil toplamak için."
    show natsuki md
    mc "Delil mi? Bu bir cinayet soruşturması değil."
    show natsuki mh e4a b1f
    n "Daha beter. Bu bir kalem soruşturması."
    show natsuki md
    mc "Aynı ciddiyetle söyleme şunu."

    scene bg living_room
    with dissolve_scene_full

    "Yuri kapıyı açtı. İkimizi görünce şaşırdı."
    show yuri turned casual me e1a b1b zorder 2 at t11
    y "A... Natsuki de mi geldi?"
    show yuri md
    show natsuki turned casual lhip mh b1c zorder 2 at t21
    show yuri turned casual me e1a b1b zorder 2 at t22
    n "Evet geldim. Bir sorunum mu var?"
    show natsuki md
    show yuri turned casual mb e1b b2a
    y "Yok, yok. Ne kadar... güzel bir sürpriz."
    show yuri ma
    "Yuri'nin gözü Natsuki'nin sırt çantasına kaydı."
    "Sonra bana baktı."
    "Sonra tekrar çantaya baktı."
    "Bir şeylerden şüphelendiği kesindi."

    show yuri turned casual mh e1a b1a
    y "Peki... koleksiyonu görmek istiyorsunuz demek?"
    show yuri md
    mc "Evet. İkimiz de merak ettik."
    show natsuki mh e1a b1f
    n "Ben merak falan etmedim. Ben sadece pembe kalemimi-"
    show natsuki md
    mc "Natsuki."
    show natsuki mc e2a b1c
    n "Tamam tamam. Merak ettik."
    show natsuki ma

    show yuri turned casual mb e2a b2a
    y "O zaman... başlayalım."
    show yuri ma

    show yuri at thide
    show natsuki at thide
    hide yuri
    hide natsuki

    "Yuri bizi odasına götürdü."

    scene bg yuri_odasi
    with wipeleft_scene
    "Dolabı açtı."
    "Ve işte oradaydı."
    "Kalem imparatorluğu."

    "Kutular, kavanozlar, çekmeceler... hepsi kalem doluydu."
    "Renklerine göre ayrılmışlardı."
    "Bazılarının üzerinde küçük notlar vardı."
    "Bazılarının üzerinde... fotoğraflar mı vardı?"

    show natsuki turned casual n5 mg e1h b1f zorder 2 at t11
    with vpunch
    n "BU NE LAN?!"
    show natsuki md
    mc "Bu... bu bir müze."
    show natsuki mh e4a b1f
    n "Müze değil bu, delilik bu!"
    show natsuki md

    show natsuki at t21
    show yuri turned casual mb e1b b2a zorder 2 at t22
    y "Her birinin bir hikayesi var."
    show yuri ma
    show natsuki mh e1g
    n "Hikaye falan yok! Bu benim kalemim!"
    show natsuki md
    show natsuki at h21
    "Natsuki pembe kalemi kaptı."
    show cg natsuki_kalem h zorder 10
    with dissolve
    "Kalemi göğsüne bastırdı."

    show natsuki mc e1d b1a
    show cg natsuki_kalem e
    n "Sonunda... sonunda seni buldum."
    show natsuki ma
    show natsuki at d21
    show cg natsuki_kalem h
    "Kaleme sarıldı. Cidden sarıldı."
    hide cg
    with dissolve
    mc "Natsuki... kalemle konuşuyorsun."
    show natsuki mh e1a b1c
    show natsuki at h21
    n "SEN KARIŞMA!"
    show natsuki md

    show yuri turned casual mh e4d b2c
    y "Onu almak zorunda mısın?"
    y "O koleksiyonumun en... canlı parçasıydı."
    show yuri md
    show natsuki mh e1g b1f
    show natsuki at h21
    n "CANLI FALAN DEĞİL, PLASTİK BU!"
    show natsuki md
    with vpunch
    mc "İkiniz de susun!"

    "İkisi de bana baktı."
    "Derin bir nefes aldım."

    mc "Yuri. İnsanların eşyalarını izinsiz almak kötü. Bunu biliyorsun."
    mc "Natsuki. Kalemini geri aldın. Tamam."
    mc "Şimdi ikiniz de sakinleşin, yoksa ben bu odadan çıkıp gidiyorum."
    show yuri turned casual mk e2c b2a
    y "..."
    show yuri mj
    show natsuki mh e2b b1b
    n "..."
    show natsuki md
    mc "Yuri, neden kalem çalıyorsun? Gerçek sebep."
    show yuri turned casual mh e4a b2c
    y "Ben... insanlarla nasıl konuşacağımı bilmiyorum."
    y "Birinden hoşlandığımda ya da birine yakın hissettiğimde..."
    y "Ona ait bir şey almak istiyorum."
    y "Saçma olduğunu biliyorum."
    show yuri md
    show natsuki mh e1a b1b
    n "Saçma olduğu kesin."
    show natsuki e4a md
    n "Ama... anladım galiba."
    show natsuki md
    mc "Anladın mı?"
    show natsuki mh e1a b1c
    n "Ben de sinirlendiğimde insanların manga'larını izinsiz alıyorum."
    n "Yani... tamamen aynı şey değil ama..."
    n "Birazcık aynı."
    show natsuki md
    show yuri turned casual mb e1a b2a
    y "Gerçekten mi?"
    show yuri ma
    show natsuki mc e2a b1c
    n "Bu seni haklı çıkarmıyor, mor saçlı sapık."
    show natsuki ma
    show yuri turned casual mb e1b b2a
    y "Haklı çıkarmadı zaten. Teşekkür ederim."
    show yuri ma

    "Ortama garip bir barış çöktü."
    "Tuhaf, kırılgan, ama gerçek bir barış."

    mc "O zaman anlaşma şu."
    mc "Yuri, kimsenin kalemini izinsiz almayacaksın."
    mc "Natsuki, pembe kalemin sende."
    mc "Ve ben... artık kalemlerime isim yazacağım."
    show natsuki mh e1a b1a
    n "Zaten yazıyordun, o yüzden bu kadar sapıttı."
    show natsuki md
    mc "YARDIM EDİYORUM ŞU AN, SUS."
    show yuri turned casual mb e2a b2a
    y "Peki... bir şartım var."
    show yuri ma
    mc "Nedir?"
    show yuri shy casual n4 m4 e2 b2
    y "[player]... bana ara sıra kalem ödünç verebilir misin?"
    show yuri at h11
    y "Ama isteyerek! Söz veriyorum sadece isteyeceğim!"
    show yuri m1
    mc "Tamam. Ama etiket yapıştırmak yok."
    show yuri turned casual mb e1d b2a
    y "Etiketsiz olur mu ki..."
    show yuri ma
    mc "Yuri."
    show yuri turned casual mb e1b b2a
    y "Tamam tamam. Etiketsiz."
    show yuri ma

    scene bg residential_day
    with wipeleft_scene

    "O günden sonra işler tuhaf bir normaline döndü."
    "Yuri kalem çalmayı bıraktı. Çoğunlukla."
    "Natsuki pembe kalemini gözünün önünden ayırmadı."
    "Ben de her gün çantamı kontrol ettim."

    "Ama en garip şey şuydu:"
    "Yuri'yle daha çok konuşmaya başladık."
    "Natsuki'yle de."
    "Üçümüz birlikte takılmaya başladık."

    scene bg club_day
    with wipeleft_scene

    "Bir gün kulüpte Yuri bana küçük bir kutu uzattı."
    show yuri turned mb e1a b1a zorder 2 at t11
    y "Bu senin için."
    show yuri ma
    mc "Nedir?"
    show yuri turned mb e2a b2a
    y "Aç."
    show yuri ma
    "Kutuyu açtım. İçinde yepyeni, güzel bir kalem vardı."
    "Üzerinde küçük bir not yapıştırılmıştı:"
    show screen etiket_karti("Çalıntı değil. Söz.", aci=2, x=1000)
    "{i}\"Çalıntı değil. Söz.\"{/i}"
    mc "Teşekkür ederim, Yuri."
    hide screen etiket_karti
    show yuri turned mb e1d b2c
    y "İstersen... bununla birlikte bir şeyler yazabiliriz."
    show yuri ma
    show natsuki turned lhip mc b1a e1a zorder 2 at t21
    show yuri at t22
    n "Uuu, şiir randevusu mu?"
    show natsuki ma
    show yuri shy n4 m4 e2 b2
    show yuri at h22
    y "S-Sadece yazma egzersizi!"
    show yuri m1
    mc "İkiniz de susun ya."

    # Siir etkisi: 2. gun siirini Natsuki begendiyse
    if poemwinner.get(2) == "natsuki":
        show natsuki mh e4a b1f
        n "Bu arada [player]..."
        n "Senin o şiirindeki satır. 'Kalbim kurşun kalem gibi, ucu sende.'"
        show natsuki md
        mc "Ezberlediğini söylemiştin."
        show natsuki n5 mg e1h b1f
        n "SUS!"
        show natsuki mc b1a e1a
        n "Al şunu. Yedek pembe kalemim."
        show natsuki ma
        "Natsuki elime pembe bir kalem tutuşturdu. Ucunda küçük bir kalp vardı."
        show yuri turned mh e4d b2c
        y "..."
        show yuri at segirme
        "Yuri'nin gözü seğirdi."
        show yuri md
        "Bu kalemi ölene kadar cebimden çıkarmayacaktım."
        "Çünkü çıkarırsam, Yuri alacaktı."

    "Gülümsedim."
    "Hayatım hâlâ garipti."
    "Ama en azından artık kalemlerim güvendeydi."
    "Çoğunlukla."

    $ son_kaydet("natsuki")
    return

label ending_sacma:

    mc "Yuri."
    mc "Bak."
    mc "Sakin ol."
    mc "Bu. Sadece. Bir. Kalem."
    show yuri turned n2 mh e1h b2b rup lup zorder 2 at t11
    y "..."
    show yuri ml
    y "Ne... dedin?"
    show yuri md
    mc "Sadece bir kalem dedim. Abartıyorsun."
    show yuri turned n4 me e4d b3c
    y "S-Sadece..."
    y "Bir... kalem... mi?"
    show yuri md
    mc "Evet. Altı liralık bir şey. Kırtasiyede ondan yüz tane var."
    show yuri turned ml e1h b2b
    y "S-Sen... benim kalemlerimi... sıradan... bir..."
    show yuri md
    mc "Evet. Sıradan."
    show yuri at segirme
    "Yuri'nin gözü seğirdi."
    show yuri turned n4 me e4d b3c
    y "Sadece... bir... kalem..."
    show yuri turned n4 me e4d b3c zorder 2 at faint
    pause 2.5
    hide yuri
    play sound fall
    "GÜM."
    "Yuri yere yığıldı."

    with vpunch
    mc "CİDDEN Mİ?"
    mc "YİNE Mİ BAYILDI BİRİ?"
    mc "BEN NE DEDİM Kİ?!"

    "Kulüp odasında kimse kıpırdamadı."
    "Bir sessizlik oldu."
    "Sonra tanıdık bir ses duyuldu."

    show monika forward mb zorder 2 at t11
    m "Pardon."
    m "Bölüyorum."
    show monika ma
    mc "Monika? Ne oluyor?"
    show monika lpoint n1 mh e1a b1f
    m "Şöyle oluyor, [player]."
    m "Bu modun yazarı bir kalem yüzünden dört farklı son yazdı."
    m "Dört."
    show monika md
    mc "Ne?"
    show monika mh e4a b3b
    m "Bir tanesinde kırtasiyeciler var."
    m "Bir tanesinde dedektiflik oynuyorsun."
    m "Bir tanesinde Yuri'yle şiir yazıyorsun."
    m "Hepsi. Bir. Kalem. Yüzünden."
    show monika md
    mc "Monika sen neden dördüncü duvarı kırıyorsun?"
    show monika lpoint mb e1d b1a
    m "Çünkü artık dayanamadım."
    m "Bu dosyada yeterince kalem kelimesi geçti."
    show monika ma
    mc "Ne yapacaksın?"
    show monika mh e1a b1f
    m "Basit."
    m "Sorunu kaynaktan çözeceğim."
    show monika md

    play music t7g

    show monika forward mb e1d b1a
    m "Oyundaki tüm kalemleri siliyorum."
    show monika ma
    mc "NE?!"
    show monika lpoint n1 mh e4a b3b
    show monika at f11
    m "Üç..."
    show monika md
    mc "MONIKA DUR!"
    show monika mh e1a b1f
    show monika at yaklas_hizli
    m "İki..."
    show monika md
    mc "BUNU YAPAMAZSIN!"
    show monika mb e1d
    m "Bir."
    show monika ma
    show screen tear(20, 0.1, 0.1, 0, 40)
    play sound s_kill_glitch1
    pause 0.25
    stop sound
    hide screen tear
    stop music
    window hide
    show screen bsod("KALEM_BULUNAMADI", "kalem.sys")
    $ renpy.pause(4.0, hard=True)
    hide screen bsod

    stop music fadeout 1.0
    scene black
    with dissolve_scene_full

    "..."
    "..."
    "..."

    scene bg club_day
    with dissolve_scene_full
    play music t3

    "Ertesi gün kulübe girdim."
    "Yuri masasında oturuyordu."
    "Önünde kağıt vardı."
    "Elinde hiçbir şey yoktu."
    "Parmakları boşlukta kalem tutuyormuş gibi kıvrılmıştı."

    show yuri turned me e1a b1b zorder 2 at t11
    y "A... [player]."
    y "Affedersin, bugün yazamayacağım."
    show yuri md
    mc "Neden?"
    show yuri turned mh e4d b2c
    y "Kalemim yok."
    y "Kimsenin kalemi yok."
    y "Dünyadaki tüm kalemler... kaybolmuş."
    show yuri md
    mc "Garip."
    show yuri turned mb e1b b2a
    y "Evet."
    y "Çok garip."
    show yuri ma

    "Natsuki köşeden bağırdı."
    show natsuki turned lhip mh b1f zorder 2 at t21
    show yuri at t22
    with vpunch
    n "EN AZINDAN ARTIK KİMSE BENİM PEMBE KALEMİMDEN BAHSETMİYOR!"
    show natsuki md
    show yuri turned mb e2a b2a
    y "Hangi pembe kalem?"
    show yuri ma
    show natsuki n5 mg e1h b1f
    show natsuki at h21
    n "HİÇBİR ŞEY! UNUT GİTTİ!"
    show natsuki md

    "Monika masasında oturmuş, mutlu mutlu gülümsüyordu."
    "Masasında tek bir şey vardı."
    "Bir klavye."
    "Ve ekranında açık bir dosya:"
    "{i}\"hikaye.rpy — 0 tane 'kalem' bulundu.\"{/i}"

    "Monika bana baktı ve göz kırptı."

    "Ben de kalemsiz bir hayatın ne kadar saçma olacağını düşündüm."

    "Çok saçmaydı."

    $ son_kaydet("sacma")
    return
