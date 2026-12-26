# MoodLens • Türkçe duygu analizi

Bir metinde heyecan ve kaygı birlikte bulunabilir. MoodLens, Gemini ile dokuz kategoride tahmini payları, baskın ve ikincil duyguyu, kısa gerekçeyi ve modelin güven beyanını gösterir. Düşük güven veya birincilik eşitliğinde uyarı verir. Eşitlikte ilk dönen etiket tabloda birinci kabul edilir.

[Akış şeması](docs/akis_semasi.md) · [Temsili arayüz](docs/onizleme.png) · [Geliştirme notları](NOTLAR.md)

## Windows 64 bit için hızlı başlangıç

ZIP dosyasının tamamını kısa bir yerel yola ayıkla ve MoodLens.exe dosyasını aç. İlk açılışta packages içindeki sekiz parçadan Python ve bağımlılıklar runtime klasörüne kurulur. Kurulum için terminal veya ayrıca Python gerekmez. Konsolu açık tut. Tarayıcı açılmadıysa konsoldaki yerel adresi kullan.

Kendi Gemini API anahtarını uygulamadaki gizli alana gir ve Enter tuşuna bas. Anahtar bu alandan diske yazılmaz. Yeni analizler için internet gerekir. Alternatif olarak yerel .env dosyası kullanılabilir. Anahtarını ve .env dosyanı paylaşma.

Başlatıcının kaynak kodu launcher/MoodLens.cs dosyasındadır. packages klasörünü olduğu gibi koru. Çalışma ortamı kurulduktan sonra oluşan runtime klasörünü GitHub’a ekleme.

## Windows ve VS Code ile çalıştırma

Proje kökünü aç. Python 3.13 ile denendi. İlk kurulumda aşağıdaki komutları PowerShell içinde çalıştır. Mevcut .env dosyanı koru.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

[Google AI Studio](https://aistudio.google.com/apikey) anahtarını yalnızca yerel .env dosyasında GEMINI_API_KEY= sonrasına ekle. Anahtarı paylaşma. Ücretsiz katman kullanan projeyi seç. Kişisel veri gönderme. VS Code içinde Python: Select Interpreter ile .venv ortamını seç.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Örnek seç veya sentetik metin yaz. İlk analiz için Google’a istek gönderilir. Aynı oturumda aynı metin ve model için önceki sonuç kullanılır. Geçmiş temizlenince yeni istek gönderilir. Geçmiş yalnızca oturumda tutulur ve CSV olarak indirilebilir. Anahtarı değiştirirsen uygulamayı yeniden başlat.

## Veri ve ölçüm

[18 sentetik Türkçe örnek](data/test.csv) bu proje için oluşturuldu. Her kategoriye iki beklenen etiket atandı. Model testi sekmesinde Testi çalıştır düğmesi tüm metinleri tek istekte gönderir. Beklenen etiketler isteğe eklenmez. Birlikte gönderilen örnekler birbirini etkileyebilir.

Testten sonra [sonuçlar](outputs/sonuclar.csv), [sınıf bazlı metrikler](outputs/metrikler.csv) ve [özet](outputs/ozet.md) oluşur. Precision bir etiketi alan tahminlerin ne kadarının doğru olduğunu, recall o etiketin kaç örneğinin bulunduğunu gösterir. F1 bunların harmonik ortalamasıdır. Tanımsız değerler sıfır sayılır.

Windows'ta aşağıdaki komutlarla çevrimdışı testleri çalıştır ve raporu oluştur. Rapor komutu gerçek sonuçlar varsa bu dosyanın sonundaki tabloyu da yeniler.

```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe rapor.py
```

## Sınırlılıklar

- İki örnek üzerinden hesaplanan sınıf başarısı geniş bir topluluğa genellenemez.
- İroni ve birden çok duygu içeren cümlelerde etiket yoruma açıktır.
- Yüzdeler ve güven beyanı kalibre edilmiş olasılıklar değildir.
- Kota, erişim ve model değişiklikleri sonuçları etkileyebilir.

## Resmî kaynaklar

26 Aralık 2026 tarihinde erişilen Google belgeleri · [Model ve ücretsiz katman](https://ai.google.dev/gemini-api/docs/pricing) · [Kota](https://ai.google.dev/gemini-api/docs/rate-limits) · [JSON yanıtı](https://ai.google.dev/gemini-api/docs/structured-output)

## Beş örneğin sonuçları

| Metin | Beklenen | Baskın | Güven |
|---|---|---|---|
| Sonunda tatile çıktık, içim sevinç dolu! | Mutluluk | Mutluluk | Emin |
| Karanlıkta bir çığlık duyunca korkudan donakaldım. | Korku | Korku | Emin |
| Toplantı saat üçte başlayacak. | Nötr | Nötr | Emin |
| Yarın mezun oluyorum, sabırsızlanıyorum ama ayrılık da içimi burkuyor. | Heyecan | Heyecan | Emin değil |
| Bir anda kar yağmaya başlayınca gözlerime inanamadım. | Şaşkınlık | Şaşkınlık | Emin |
