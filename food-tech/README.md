<div align="center">
  <img src="../_ASSETS/food_tech_banner.png" alt="Food-Tech Banner" width="100%">
</div>

# 🧪 Food-Tech & AI Araçları

Geleceğin mutfağında sadece bıçaklar değil, algoritmalar da konuşuyor. İşte şefler için temel AI araç seti.

## 🛠️ Temel Araçlar

| Araç | Kullanım Alanı | Açıklama |
| :--- | :--- | :--- |
| **ChatGPT / Claude** | Reçete ve Menü Yazımı | İçerik üretimi, çeviri ve yaratıcı beyin fırtinası. |
| **Midjourney** | Sunum Tasarımı | Tabaklama (plating) fikirlerini görselleştirme. |
| **FlavorGraph** | Aroma Eşleşmesi | Moleküler düzeyde malzeme uyum analizi. |
| **Nutritics** | Besin Analizi | AI destekli kalori ve alerjen hesaplama. |

## 🔗 Faydalı API'ler

- [Spoonacular API](https://spoonacular.com/food-api): Reçete yönetimi ve malzeme veritabanı.
- [Edamam API](https://developer.edamam.com/): Besin analizi ve diyet filtreleme.
- [OpenAI API](https://openai.com/api/): Kendi mutfak botunuzu oluşturmak için.

## 🔋 AI Model Seçim Matrisi (Selection Matrix)

Hangi görev için hangi yapay zeka türünü kullanmalısınız?

| Görev | AI Türü | Örnek Uygulama |
| :--- | :--- | :--- |
| **Yaratıcı Yazım** | LLM (Large Language Model) | Reçete inovasyonu, menü hikayeleştirme. |
| **Görsel Denetim** | Computer Vision (CV) | Tabaklama standart kontrolü, atık analizi. |
| **Tahminleme** | Predictive Analytics | Stok seviyesi ve satış projeksiyonu. |
| **Kimyasal Eşleşme** | Molecular AI | Aroma bileşenleri ve tat sinerjisi haritalama. |

---

## 🏛️ Akıllı Donanım Entegrasyonu (Hardware)

Geleceğin mutfağı, fiziksel ve dijitalin kusursuz birleşimidir.

### 🍱 Desteklenen Ekipmanlar & Protokoller:
- **Smart Ovens (IoT)**: Rasyonel SelfCookingCenter API entegrasyonu için JSON tabanlı reçete aktarımı.
- **AI-Dashcams**: Mutfak hattındaki iş akışını izleyen ve darboğazları tespit eden görsel analiz sistemleri.
- **Digital Scales**: Stok seviyelerini anlık olarak `src/inventory_predictor.py` modülüne aktaran tartı sistemleri.
- **Otomatik Tartım Sistemleri**: Atık kutularına entegre edilen ve atılan malzemenin türünü/ağırlığını AI kamera ile saptayan sistemler (ör: Winnow).
- **Hassas Robotik Kollar**: Tekrarlayan görevler (garnitür yerleştirme, sos damlatma) için AI destekli vizyon sistemleri.

---

## 💻 Yazılım Ekosistemi (Software Stack)

| Yazılım Tipi | Önerilen Çözüm | AI Yeteneği |
| :--- | :--- | :--- |
| **POS & Sipariş** | [Toast](https://pos.toasttab.com/) | Satış tahmini ve dinamik fiyatlandırma. |
| **Envanter Yönetimi** | [MarketMan](https://www.marketman.com/) | Otomatik sipariş ve reçete maliyet takibi. |
| **Mutfak Analitiği** | [Galley](https://www.galleysolutions.com/) | Malzeme kullanım verimliliği ve menü mühendisliği. |

---

## ☁️ Bulut Entegrasyon Rehberi (Step-by-Step)

Yerel Python betiklerinizi (`src/`) profesyonel bir bulut veri tabanına nasıl bağlarsınız?

1.  **API Anahtarlarını Alın**: POS sisteminizden (örn. Toast) API erişim anahtarlarını isteyin.
2.  **Veri Gönderimi**: `requests` kütüphanesini kullanarak günlük raporlarınızı otomatik olarak buluta push edin.
3.  **Hata Yönetimi**: Bağlantı koptuğunda verilerin yerelde saklanıp (cache), bağlantı geldiğinde senkronize edilmesi için `retry` mekanizması kurun.

## 🧬 Moleküler Simülasyon
AI, moleküler düzeyde malzeme etkileşimlerini simüle ederek yeni doku kombinasyonları keşfetmenize yardımcı olur. Örneğin, bitki bazlı proteinlerin ısı altındaki davranışını tahmin ederek "mükemmel doku"yu oluşturmak artık matematiksel bir süreçtir.
