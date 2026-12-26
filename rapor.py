"""Windows'ta proje klasöründen çalıştır. Yalnızca kaydedilmiş test sonuçlarını okur."""
from pathlib import Path
import textwrap

import pandas as pd
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

for name, file in [("normal", "arial"), ("bold", "arialbd")]:
    pdfmetrics.registerFont(TTFont(name, f"C:/Windows/Fonts/{file}.ttf"))

source = Path("outputs/sonuclar.csv")
ready = source.exists()
target = "docs/rapor.pdf" if ready else "docs/rapor_taslak.pdf"
pdf = Canvas(target, pagesize=(595, 842))
pdf.setTitle("MoodLens | Türkçe duygu analizi")


def line(y, text, size=11, bold=False, x=42, color="#20263E"):
    pdf.setFont("bold" if bold else "normal", size)
    pdf.setFillColor(color)
    pdf.drawString(x, 842-y, text)


def paragraph(y, text):
    for part in textwrap.wrap(text, 87):
        line(y, part)
        y += 17


def page(number, title):
    label = "MOODLENS     /     BULUT BİLİŞİM VE YAPAY ZEKÂ"
    if not ready:
        label += "     /     TASLAK"
    line(54, label, 10, True, color="#6446C7")
    line(102, title, 25, True)
    line(802, f"Türkçe duygu analizi     /     {number}     —     2", 10)


page(1, "Metindeki duyguları ayırt etmek")
line(153, "İçindekiler", 15, True)
line(181, "01   Amaç, yöntem ve algoritma                02   Bulgular ve değerlendirme")
line(237, "Amaç ve yöntem", 15, True)
paragraph(266, "MoodLens, Türkçe metindeki baskın ve ikincil duyguyu gösterir. Gemini dokuz etiket arasından duygu payları önerir. Her etiket için elle hazırlanmış iki sentetik örnek bulunur. Test sırasında yalnızca metinler ve sıra numaraları gönderilir. Beklenen etiketler karşılaştırma için bilgisayarda kalır.")
line(399, "Algoritma", 15, True)
steps = [
    "Metni ve API anahtarını kontrol et. Eksik bilgi varsa işlemi durdur.",
    "Gemini’den duygu puanları, kısa gerekçe ve güven beyanı iste.",
    "Bağlantı, kota, erişim ve boş yanıt hatalarını kullanıcıya bildir.",
    "Etiketleri ve toplamı doğrula. Puanları büyükten küçüğe sırala.",
    "Eşitlik veya düşük güvende uyarı ver. Dağılımı grafikle göster.",
    "Testte baskın etiketleri karşılaştır ve sonuçları CSV’ye kaydet."]
for i, step in enumerate(steps):
    line(438+i*38, f"0{i+1}", 11, True, color="#6446C7")
    line(438+i*38, step, x=78)
line(697, "Değerlendirme ölçütü", 15, True)
paragraph(726, "Doğruluk, doğru tahminlerin oranıdır. Makro F1 her kategorinin F1 değerine eşit ağırlık verir. Hesaplamada yalnız baskın duygu kullanılır.")
pdf.showPage()
page(2, "Bulgular ve değerlendirme")
if ready:
    data = pd.read_csv(source)
    metrics = pd.read_csv("outputs/metrikler.csv", index_col=0)
    correct = data["Beklenen"] == data["Baskın"]
    line(144, f"{data['Model'][0]}     /     {correct.sum()} doğru tahmin     /     {len(data)} örnek", 12, True)
    line(175, f"Doğruluk  {correct.mean():.1%}       Makro F1  {metrics.loc['macro avg', 'f1-score']:.3f}", 14, True)
    line(220, "Beş örnek", 15, True)
    for i, row in data.iloc[[0, 3, 8, 13, 15]].reset_index(drop=True).iterrows():
        y = 252 + 55*i
        line(y, row["Metin"], 10)
        line(y+18, f"Beklenen   {row['Beklenen']}      /      Tahmin   {row['Baskın']}      /      {row['Güven']}", 10, True, color="#6446C7")
    line(540, "Yorum", 15, True)
    example = data[~correct].iloc[0] if not correct.all() else data.iloc[13]
    paragraph(566, f"İncelenen örnek “{example['Metin']}” için beklenen etiket {example['Beklenen']}, tahmin {example['Baskın']}. Modelin gerekçesi şöyleydi. " + textwrap.shorten(example["Gerekçe"], 145, placeholder="…"))
else:
    paragraph(165, "Gemini testi henüz çalıştırılmadı. Bu taslak teslim için hazır değildir. Model testi tamamlanınca rapor.py dosyasını yeniden çalıştır.")
line(698, "Sınırlılıklar", 15, True)
paragraph(726, "Her sınıfta iki örnek olması genelleme gücünü sınırlar. İroni ve karma duygularda farklı yorumlar mümkündür. Modelin verdiği paylar kalibre edilmiş olasılıklar değildir. Başka bir çalıştırmada sonuçlar değişebilir.")
pdf.save()
if ready:
    readme = Path("README.md")
    title = "## Beş örneğin sonuçları"
    start = readme.read_text(encoding="utf-8").split(title)[0]
    table = ["| Metin | Beklenen | Baskın | Güven |", "|---|---|---|---|"]
    for i in [0, 3, 8, 13, 15]:
        row = data.iloc[i]
        table.append(f"| {row['Metin']} | {row['Beklenen']} | {row['Baskın']} | {row['Güven']} |")
    readme.write_text(start + title + "\n\n" + "\n".join(table) + "\n", encoding="utf-8")
print(target)
