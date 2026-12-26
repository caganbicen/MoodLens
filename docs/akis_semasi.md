# MoodLens işlem akışı

```mermaid
flowchart TD
 A[Metin girişi] --> B{Metin ve anahtar var mı?}
 B -- Hayır --> C[Uyarı göster]
 B -- Evet --> Q{Oturum geçmişinde var mı?}
 Q -- Evet --> L
 Q -- Hayır --> D[Gemini'ye yalnız metin ve sıra numarası gönder]
 D --> E{Başarılı yanıt mı?}
 E -- Hayır --> F[429, anahtar veya bağlantı hatasını bildir]
 E -- Evet --> G{JSON, etiketler ve toplam geçerli mi?}
 G -- Hayır --> H[Boş veya hatalı yanıt uyarısı]
 G -- Evet --> I[Duyguları puan sırasına koy]
 I --> J{Model emin ve ilk sıra tek mi?}
 J -- Hayır --> K[Emin değilim uyarısı]
 K --> L[Grafik, gerekçe ve geçmiş]
 J -- Evet --> L
 L --> M[İsteğe bağlı CSV indir]
 T[18 örneklik model testi] --> N[Aynı analiz ve doğrulamayı uygula]
 N --> O[Baskın etiketi beklenenle karşılaştır]
 O --> P[Sonuçları ve metrikleri outputs klasörüne yaz]
```
