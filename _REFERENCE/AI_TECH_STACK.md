# 🛠️ AI Gastronomy Tech Stack

Chef-Prompt ekosisteminin teknik mimarisi ve AI katmanları.

## 🏗️ Mimari Şema

```mermaid
graph TD
    subgraph "Mutfak Giriş Katmanı"
        A[POS Verileri] --> B(Predictive Analytics)
        C[Envanter Sensörleri] --> B
    end

    subgraph "Zeka Merkezi (Chef-Prompt Core)"
        B --> D{AI İşleme Birimi}
        D --> E[NLP: Menu & Reçete Yazımı]
        D --> F[CV: Tabaklama Analizi]
        D --> G[ESG: Sürdürülebilirlik Puanlama]
    end

    subgraph "Çıkış & Deneyim"
        E --> H[Mutfak Operasyon Ekranı]
        F --> I[Görsel Sunum Standartları]
        G --> J[Yıllık ESG Raporu]
    end
```

## 🧠 Kullanılan AI Teknolojileri

| Katman | Teknoloji | Fonksiyon |
| :--- | :--- | :--- |
| **Bilişsel (Cognitive)** | LLM (Claude/GPT-4) | Reçete inovasyonu ve duyusal tasarım. |
| **Tahminleme (Predictive)** | XGBoost / Time-Series | Envanter ve satış projeksiyonları. |
| **Görsel (Vision)** | CNN / SAM (Segment Anything) | Tabaklama simetrisi ve renk analizi. |
| **Moleküler (Molecular)** | Chemical Compound Mapping | Aroma eşleşme ve moleküler simülasyon. |

---

> [!NOTE]
> Bu teknoloji yığını, modüler bir yapıya sahiptir. Gelecek fazlarda blockchain tabanlı tedarik zinciri izlenebilirliği (Faz 7) eklenmesi planlanmaktadır.
