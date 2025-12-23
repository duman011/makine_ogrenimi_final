"""
disease_info.py
Hastalık açıklamalarını (nedenler, belirtiler, önlemler) tutan sabit sözlük.
Anahtar formatı: "Plant||Disease" (aynı format eğitimde kullanıldı).

Eksik anahtarlar için `DEFAULT_INFO` dönecek.
"""


# Temel sabit açıklamalar (örnekler). İhtiyaca göre genişletin.
"""
disease_info.py
Hastalık açıklamalarını (nedenler, belirtiler, önlemler) tutan sabit sözlük.
Anahtar formatı: "Plant||Disease" (aynı format eğitimde kullanıldı).

Eksik anahtarlar için `DEFAULT_INFO` dönecek.
"""

# Temel sabit açıklamalar (örnekler). İhtiyaca göre genişletin.
DISEASE_INFO = {
    'Tomato||Early blight': {
        'name': 'Domates - Erken Yanıklık',
        'neden': (
            'Alternaria türleri gibi mantarların neden olduğu yaygın bir yaprak hastalığıdır. '
            'Sıcak ve ılık hava koşulları ile birlikte yüksek nem, '
            'yaprakların uzun süre ıslak kalması (yağmur, çiğ veya üstten sulama) '
            'hastalığın hızla yayılmasına neden olur. '
            'Toprakta kalan bitki artıkları ve zayıf gelişen bitkiler hastalığa daha duyarlıdır.'
        ),
        'belirtiler': (
            'Genellikle alt ve yaşlı yapraklarda küçük kahverengi lekeler şeklinde başlar. '
            'Bu lekeler zamanla büyüyerek halka halka (hedef tahtası görünümü) bir yapı alır. '
            'İlerleyen safhalarda yapraklar sararır, kurur ve dökülür. '
            'Bu durum bitkinin fotosentez kapasitesini düşürerek verim kaybına yol açar.'
        ),
        'onlem': (
            'Hasta yapraklar erken dönemde kesilerek ortamdan uzaklaştırılmalıdır. '
            'Bitkiler arasında yeterli mesafe bırakılarak hava dolaşımı sağlanmalıdır. '
            'Üstten sulama yerine damlama sulama tercih edilmelidir. '
            'Ekim nöbeti uygulanmalı ve gerekirse etikete uygun mantar ilaçları kullanılmalıdır.'
        )
    },

    'Tomato||Late blight': {
        'name': 'Domates - Geç Yanıklık',
        'neden': (
            'Phytophthora infestans gibi patojenlerin neden olduğu, çok hızlı yayılan '
            've ciddi ürün kayıplarına yol açabilen bir hastalıktır. '
            'Serin ve nemli hava koşulları hastalığın gelişmesi için son derece uygundur.'
        ),
        'belirtiler': (
            'Yapraklarda düzensiz, koyu renkli ve ıslak görünümlü lekeler oluşur. '
            'Nemli koşullarda yaprağın alt yüzeyinde beyazımsı küf tabakası görülebilir. '
            'Gövde ve meyvelerde çürüme meydana gelir ve bitki kısa sürede çöker.'
        ),
        'onlem': (
            'Şiddetli enfekte olmuş bitkiler imha edilmelidir. '
            'Sık dikimden kaçınılmalı ve iyi havalandırma sağlanmalıdır. '
            'Üstten sulama azaltılmalı ve koruyucu ilaçlama programı uygulanmalıdır.'
        )
    },

    'Tomato||healthy': {
        'name': 'Domates - Sağlıklı',
        'neden': (
            'Bitkide herhangi bir fungal, bakteriyel veya viral hastalık belirtisi bulunmamaktadır. '
            'Uygun çevresel koşullar ve dengeli bakım sayesinde sağlıklı gelişim sürmektedir.'
        ),
        'belirtiler': (
            'Yapraklar canlı yeşil renktedir ve homojen bir yapıya sahiptir. '
            'Lekelenme, çürüme veya deformasyon gözlenmez.'
        ),
        'onlem': (
            'Düzenli sulama ve dengeli gübreleme yapılmalıdır. '
            'Bitkiler düzenli olarak kontrol edilerek olası hastalıklar erken tespit edilmelidir.'
        )
    },

    'Potato||Early blight': {
        'name': 'Patates - Erken Yanıklık',
        'neden': (
            'Alternaria türü mantarların neden olduğu yaygın bir patates hastalığıdır. '
            'Sıcaklık ve nemin arttığı dönemlerde görülme sıklığı artar.'
        ),
        'belirtiler': (
            'Yapraklarda halka şeklinde koyu kahverengi lekeler ortaya çıkar. '
            'Zamanla yapraklar sararır ve kurur, bu da yumru gelişimini olumsuz etkiler.'
        ),
        'onlem': (
            'Ekim nöbeti uygulanmalı ve tarladaki bitki artıkları temizlenmelidir. '
            'Havalandırma artırılmalı ve gerekirse fungisit uygulanmalıdır.'
        )
    },

    'Pepper||Bacterial spot': {
        'name': 'Biber - Bakteriyel Leke',
        'neden': (
            'Bakteriyel patojenlerin neden olduğu bu hastalık, '
            'yağmur ve sulama sırasında su sıçramasıyla yayılabilir. '
            'Sıcak ve nemli ortamlar enfeksiyon riskini artırır.'
        ),
        'belirtiler': (
            'Yapraklarda küçük, koyu renkli ve yağlı görünümlü lekeler oluşur. '
            'İleri aşamalarda yaprak dökülmesi ve meyvede kalite kaybı görülür.'
        ),
        'onlem': (
            'Temiz ve sertifikalı tohum/fide kullanılmalıdır. '
            'Üstten sulamadan kaçınılmalı ve enfekte bitki parçaları ortamdan uzaklaştırılmalıdır.'
        )
    }
}

DEFAULT_INFO = {
    'name': 'Bilgi yok',
    'neden': 'Bu hastalık için önceden tanımlanmış açıklama yok.',
    'belirtiler': 'Belirti bilgisi mevcut değil.',
    'onlem': 'Uzman tavsiyesi veya literatür araştırması önerilir.'
}

PLANT_MAP = {
    'Tomato': 'Domates',
    'Potato': 'Patates',
    'Pepper': 'Biber',
    'Pepper bell': 'Dolmalık Biber'
}

DISEASE_MAP = {
    'healthy': 'Sağlıklı',
    'Early blight': 'Erken Yanıklık',
    'Late blight': 'Geç Yanıklık',
    'Bacterial spot': 'Bakteriyel Leke',
    'Leaf Mold': 'Yaprak Küfü',
    'Septoria leaf spot': 'Septoria Yaprak Lekesi',
    'Spider mites Two spotted spider mite': 'İki Noktalı Örümcek Akarı',
    'Target Spot': 'Hedef Leke',
    'Tomato mosaic virus': 'Mozaik Virüsü',
    'Tomato YellowLeaf Curl Virus': 'Sarı Yaprak Bükülme Virüsü'
}


# EK: veri setindeki tüm klasörlere yönelik Türkçe açıklamalar (genel, örnek)
# Anahtar formatı modelde kullanılan normalization ile eşleşecek şekilde 'Plant||Disease' veya benzeri varyantlarda aranır.
DISEASE_INFO.update({
    'Pepper||bell||Bacterial spot': {
        'name': 'Dolmalık Biber - Bakteriyel Leke',
        'neden': (
            'Bakteriyel etkenlerin neden olduğu bu hastalık, özellikle yağmur ve sulama sırasında '
            'su sıçramasıyla yaprak ve meyve yüzeyine taşınır. '
            'Sıcak ve nemli hava koşulları bakterilerin çoğalmasını hızlandırır. '
            'Bulaşık tohum, fide ve bitki artıkları hastalığın tarlada veya serada kalıcı hale gelmesine yol açabilir.'
        ),
        'belirtiler': (
            'Yapraklarda başlangıçta küçük, koyu renkli ve yağlı görünümlü lekeler ortaya çıkar. '
            'Zamanla bu lekeler büyüyerek birleşebilir ve yaprak dokusunda yırtılma, delik görünümü oluşabilir. '
            'Meyvelerde kabuk üzerinde koyu renkli yaralar, yüzey bozuklukları ve çürüme görülebilir.'
        ),
        'onlem': (
            'Enfekte bitki parçaları derhal ortamdan uzaklaştırılmalı ve imha edilmelidir. '
            'Üstten sulamadan kaçınılmalı, su sıçraması azaltılmalıdır. '
            'Temiz ve sertifikalı tohum/fide kullanılmalı, alet ve ekipman hijyenine dikkat edilmelidir. '
            'Gerekirse bakırlı preparatlar gibi uygun ürünlerle mücadele yapılabilir.'
        )
    },

    'Pepper||bell||healthy': {
        'name': 'Dolmalık Biber - Sağlıklı',
        'neden': (
            'Bitkide herhangi bir bakteriyel, fungal veya viral hastalık belirtisi tespit edilmemiştir. '
            'Uygun çevresel koşullar ve doğru tarımsal uygulamalar sayesinde bitki sağlıklı gelişim göstermektedir.'
        ),
        'belirtiler': (
            'Yapraklar canlı yeşil renktedir ve yüzeyleri düzgündür. '
            'Lekelenme, çürüme, deformasyon veya renk bozulması gözlenmez.'
        ),
        'onlem': (
            'Düzenli sulama ve dengeli gübreleme sürdürülmelidir. '
            'Bitkiler periyodik olarak kontrol edilmeli, olası hastalıklar erken dönemde fark edilmelidir. '
            'Serada havalandırma ve genel hijyen korunmalıdır.'
        )
    },

    'Potato||Early blight': {
        'name': 'Patates - Erken Yanıklık',
        'neden': (
            'Alternaria türleri gibi mantarların neden olduğu yaygın bir patates hastalığıdır. '
            'Sıcaklık ve nemin arttığı dönemlerde daha sık görülür. '
            'Aynı tarlada üst üste patates ekimi ve toprakta kalan bitki artıkları riski artırır.'
        ),
        'belirtiler': (
            'Yapraklarda halka biçimli, koyu kahverengi lekeler oluşur. '
            'Lekeler zamanla genişler, yapraklar sararır ve kurur. '
            'Fotosentezin azalması sonucu yumru gelişimi zayıflar ve verim düşer.'
        ),
        'onlem': (
            'Ekim nöbeti uygulanmalı ve tarladaki bitki artıkları temizlenmelidir. '
            'Bitkiler arasında yeterli mesafe bırakılarak havalandırma sağlanmalıdır. '
            'Hastalık riski yüksekse uygun fungisitlerle koruyucu uygulamalar yapılabilir.'
        )
    },

    'Potato||healthy': {
        'name': 'Patates - Sağlıklı',
        'neden': (
            'Bitkide gözle görülür herhangi bir hastalık veya zararlı belirtisi bulunmamaktadır. '
            'Uygun bakım koşulları sayesinde normal ve sağlıklı gelişim devam etmektedir.'
        ),
        'belirtiler': (
            'Yapraklar homojen yeşil renkte, düzgün yapılı ve canlı görünmektedir. '
            'Lekelenme, sararma veya çürüme gözlenmez.'
        ),
        'onlem': (
            'Düzenli sulama, dengeli gübreleme ve toprak bakımına devam edilmelidir. '
            'Bitkiler düzenli aralıklarla kontrol edilerek hastalık riski izlenmelidir.'
        )
    },

    'Potato||Late blight': {
        'name': 'Patates - Geç Yanıklık',
        'neden': (
            'Phytophthora infestans gibi patojenlerin neden olduğu, çok hızlı yayılan '
            've ciddi verim kayıplarına yol açabilen bir hastalıktır. '
            'Serin ve nemli hava koşulları hastalığın gelişmesi için idealdir.'
        ),
        'belirtiler': (
            'Yapraklarda geniş, düzensiz ve koyu renkli lekeler oluşur. '
            'Nemli koşullarda yaprakların alt yüzeyinde beyazımsı küf tabakası görülebilir. '
            'Gövde ve yumrularda çürüme meydana gelebilir.'
        ),
        'onlem': (
            'Şiddetli enfekte bitkiler ortamdan uzaklaştırılmalı ve imha edilmelidir. '
            'Üstten sulama azaltılmalı ve iyi havalandırma sağlanmalıdır. '
            'Koruyucu ve önleyici fungisit uygulamaları planlanabilir.'
        )
    },

    'Tomato||Bacterial spot': {
        'name': 'Domates - Bakteriyel Leke',
        'neden': (
            'Bakteriyel patojenlerin neden olduğu bu hastalık, '
            'yağmur ve sulama sırasında su sıçramasıyla kolayca yayılabilir. '
            'Sıcak ve nemli ortamlar hastalığın şiddetini artırır.'
        ),
        'belirtiler': (
            'Yapraklarda küçük, koyu renkli benekler ve zamanla genişleyen lezyonlar oluşur. '
            'Meyvelerde yüzey bozuklukları ve kalite kaybı görülebilir.'
        ),
        'onlem': (
            'Hijyen önlemleri alınmalı, enfekte bitkiler ortamdan uzaklaştırılmalıdır. '
            'Üstten sulamadan kaçınılmalı ve gerekirse uygun kimyasal mücadele uygulanmalıdır.'
        )
    },

    'Tomato||Early blight': {
        'name': 'Domates - Erken Yanıklık',
        'neden': (
            'Alternaria türleri gibi mantarların neden olduğu yaygın bir yaprak hastalığıdır. '
            'Nemli ve ılık hava koşulları hastalığın gelişimini hızlandırır.'
        ),
        'belirtiler': (
            'Yapraklarda halka şeklinde kahverengi lekeler oluşur. '
            'İleri aşamalarda yapraklar kurur ve dökülür.'
        ),
        'onlem': (
            'Hastalıklı yapraklar uzaklaştırılmalı, iyi havalandırma sağlanmalıdır. '
            'Gerekirse uygun fungisitlerle mücadele edilmelidir.'
        )
    },

    'Tomato||healthy': {
        'name': 'Domates - Sağlıklı',
        'neden': (
            'Bitkide herhangi bir hastalık belirtisi gözlenmemektedir. '
            'Uygun bakım koşulları sağlanmıştır.'
        ),
        'belirtiler': (
            'Yapraklar canlı ve homojen renktedir, deformasyon veya lekelenme yoktur.'
        ),
        'onlem': (
            'Düzenli bakım, sulama ve bitki gözlemi sürdürülmelidir.'
        )
    },

    'Tomato||Late blight': {
        'name': 'Domates - Geç Yanıklık',
        'neden': (
            'Phytophthora infestans benzeri patojenlerin neden olduğu ciddi bir hastalıktır. '
            'Nemli ve serin hava koşulları hastalığın yayılımını artırır.'
        ),
        'belirtiler': (
            'Yapraklarda koyu, ıslak görünümlü lekeler oluşur ve bitki hızla çöker.'
        ),
        'onlem': (
            'Enfekte bitkiler yok edilmeli, koruyucu ilaçlama ve tarımsal önlemler alınmalıdır.'
        )
    },

    'Tomato||Leaf Mold': {
        'name': 'Domates - Yaprak Küfü',
        'neden': (
            'Yüksek nem koşullarında gelişen mantar etkenleri bu hastalığa neden olur.'
        ),
        'belirtiler': (
            'Yaprakların alt yüzeyinde küf benzeri lekeler ve üst yüzeyde sararma görülür.'
        ),
        'onlem': (
            'Havalandırma artırılmalı, sulama düzeni iyileştirilmeli ve gerekirse fungisit uygulanmalıdır.'
        )
    },

    'Tomato||Septoria leaf spot': {
        'name': 'Domates - Septoria Yaprak Lekesi',
        'neden': (
            'Septoria cinsi fungusların neden olduğu bir yaprak hastalığıdır.'
        ),
        'belirtiler': (
            'Yapraklarda küçük, koyu renkli ve yuvarlak lekeler oluşur.'
        ),
        'onlem': (
            'Hasta yapraklar uzaklaştırılmalı ve uygun tarımsal uygulamalar yapılmalıdır.'
        )
    },

    'Tomato||Spider mites Two spotted spider mite': {
        'name': 'Domates - İki Noktalı Örümcek Akarı',
        'neden': (
            'Akar zararlıları yapraklardan bitki özsuyunu emerek zarar verir.'
        ),
        'belirtiler': (
            'Yapraklarda sararma, ince ağ yapıları ve yaprak dökülmesi görülür.'
        ),
        'onlem': (
            'Doğal düşmanlar teşvik edilmeli ve gerekirse akar ilaçları uygulanmalıdır.'
        )
    },

    'Tomato||Target Spot': {
        'name': 'Domates - Hedef Leke',
        'neden': (
            'Fungal veya bakteriyel etkenlerin neden olabileceği bir yaprak hastalığıdır.'
        ),
        'belirtiler': (
            'Yapraklarda hedef tahtası şeklinde halkalı lekeler oluşur.'
        ),
        'onlem': (
            'Hasta bitki kısımları uzaklaştırılmalı ve uygun ilaçlama yapılmalıdır.'
        )
    },

    'Tomato||Tomato mosaic virus': {
        'name': 'Domates - Mozaik Virüsü',
        'neden': (
            'Viral bir hastalıktır ve temas, aletler veya zararlılarla yayılabilir.'
        ),
        'belirtiler': (
            'Yapraklarda mozaik desenler, renk açılmaları ve gelişme geriliği görülür.'
        ),
        'onlem': (
            'Dayanıklı çeşitler tercih edilmeli, hijyen sağlanmalı ve bulaşık bitkiler imha edilmelidir.'
        )
    },

    'Tomato||Tomato YellowLeaf Curl Virus': {
        'name': 'Domates - Sarı Yaprak Bükülme Virüsü',
        'neden': (
            'Beyaz sinekler tarafından taşınan viral bir etken bu hastalığa yol açar.'
        ),
        'belirtiler': (
            'Yapraklarda sararma, kıvrılma ve bitkide bodurluk görülür.'
        ),
        'onlem': (
            'Beyaz sinek mücadelesi yapılmalı, dayanıklı çeşitler kullanılmalı ve enfekte bitkiler uzaklaştırılmalıdır.'
        )
    }
})



def translate_parts(label: str):
    """Label formatı 'Plant||Disease' veya varyantlarını kabul edip Türkçe parçalara çevirir.
    Birkaç farklı ayrıştırma denemesi yapar (çoklu '||' varsa ilk elemanı bitki, son elemanı hastalık kabul eder).
    """
    # Normalize: collapse multiples and trim
    if '||' in label:
        parts = [p.strip() for p in label.split('||') if p.strip()]
        plant = parts[0] if parts else ''
        disease = parts[-1] if len(parts) > 1 else ''
    elif '_' in label:
        plant, disease = label.split('_', 1)
    else:
        plant, disease = label, ''

    # Temizle (alt çizgileri boşlukla değiş)
    plant = plant.replace('_', ' ').strip()
    disease = disease.replace('_', ' ').strip()

    plant_tr = PLANT_MAP.get(plant, plant)
    disease_tr = DISEASE_MAP.get(disease, disease)
    return plant_tr, disease_tr


def human_readable_label(label: str):
    plant_tr, disease_tr = translate_parts(label)
    if disease_tr:
        return f"{plant_tr} → {disease_tr}"
    return plant_tr


def get_info(label: str):
    """Verilen label için uygun açıklamayı döner; yoksa jenerik Türkçe açıklama üretir."""
    if label in DISEASE_INFO:
        return DISEASE_INFO[label]
    # Normalize anahtar denemeleri
    alt_keys = [label, label.replace('||', ' '), label.replace('||', '_')]
    for k in alt_keys:
        if k in DISEASE_INFO:
            return DISEASE_INFO[k]

    plant_tr, disease_tr = translate_parts(label)
    info = {
        'name': f"{plant_tr} - {disease_tr if disease_tr else 'Bilgi yok'}",
        'neden': 'Bu hastalık için önceden tanımlanmış detaylı bir açıklama yok.',
        'belirtiler': 'Belirti bilgisi mevcut değil.',
        'onlem': 'Uzman tavsiyesi veya literatür araştırması önerilir.'
    }
    return info
