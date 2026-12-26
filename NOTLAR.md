# Geliştirme notları

İlk paket kurulumunda PyPI adresi çözümlenemedi. Ağ erişimiyle kurulumu yeniden başlattık.
Kurulum bitmeden testleri başlatınca Python pandas paketini bulamadı.
Duygu puanlarının toplamı 100 olmadığında sonucu göstermek yerine uyarı vermeyi seçtik.
İki duygu eşit puan aldığında ilk sırayı kesin bir tahmin gibi sunmamak için güven uyarısı ekledik.
Kota sınırını tüketmeden 429 hatasını sınamak için sahte sunucu yanıtı kullandık.
Test verisindeki beklenen etiketi istek gövdesinden ayrı tuttuk.
