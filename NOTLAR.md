# MoodLens geliştirme notları

## Ne denedim?

Gemini’nin aynı cümlede birden fazla duyguyu nasıl yorumladığını görmek için “Yarın mezun oluyorum, sabırsızlanıyorum ama ayrılık da içimi burkuyor.” cümlesini denedim. Model baskın duygu olarak heyecanı, ikincil duygu olarak üzüntüyü seçti. Baskın duygudan emin olmadığını belirttiği için ekranda “Emin değilim” uyarısını gördüm.

## Ne yanlış gitti?

Uygulamayı ilk açtığımda ve bir metni analiz ederken uzun süre bekledim. Gecikmenin nereden kaynaklandığını anlamak için kütüphanelerin yüklenme süresiyle Gemini’nin yanıt süresini ayrı ayrı ölçtüm. İlk denemede kütüphanelerin yüklenmesi 5,95 saniye, Gemini’nin yanıt vermesi ise 0,98 saniye sürdü.

Projeyi GitHub’a tarayıcıdan yüklemeyi denediğimde dosya boyutuyla ilgili bir hata aldım ve ilk yüklemeyi tamamlayamadım.

## Nasıl düzelttim?

Yalnızca model testinde kullandığım scikit-learn kütüphanesini test başladığında yükleyecek şekilde kodu düzenledim. Duygu grafiğini de CSS ile çizerek Plotly bağımlılığını kaldırdım. İkinci ölçümde kütüphanelerin yüklenme süresi 2,17 saniyeye düştü.

Aynı metni tekrar analiz ettiğimde gereksiz yere API kotası harcamamak için oturum geçmişindeki sonucu kullandım. Aynı metni iki kez gönderdiğim arayüz testinde tek bir API isteği yapıldığını doğruladım.

GitHub’a yükleme sorununu GitHub Desktop kullanarak çözdüm. Yüklemeden sonra depoda boş anahtar şablonunun (`.env.example`) bulunduğunu ve gerçek anahtarı içeren `.env` dosyasının paylaşılmadığını kontrol ettim.
