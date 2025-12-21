import json

class FlavorMapperAPI:
    def __init__(self):
        # Mockup Veritabanı: Malzeme bazlı kimyasal bileşen benzerliği
        self.pairing_data = {
            "Bitter Çikolata": {
                "bileşenler": ["trimetilamin", "isovaleraldehit"],
                "eşleşmeler": [
                    {"malzeme": "Mavi Peynir", "skor": 0.85, "neden": "Yüksek trimetilamin uyumu"},
                    {"malzeme": "Kavrulmuş Soğan", "skor": 0.78, "neden": "Kükürtlü notaların kontrast dengesi"},
                    {"malzeme": "Acı Biber", "skor": 0.92, "neden": "Kapsaisin ve teobromin sinerjisi"}
                ]
            },
            "Kuzu Eti": {
                "bileşenler": ["branched-chain fatty acids", "phenols"],
                "eşleşmeler": [
                    {"malzeme": "Kahve", "skor": 0.81, "neden": "Kavrulmuş fenolik notaların uyumu"},
                    {"malzeme": "Nane", "skor": 0.88, "neden": "Terpen bazlı ferahlık kontrastı"},
                    {"malzeme": "Siyah Sarımsak", "skor": 0.95, "neden": "Maillard reaksiyonu derinliği"}
                ]
            }
        }

    def get_pairings(self, ingredient):
        print(f"\n--- [Chef-Prompt Flavor-API] Analiz Raporu: {ingredient} ---")
        data = self.pairing_data.get(ingredient)
        if not data:
            print("❌ Analiz Hatası: Malzeme veritabanında bulunamadı. AI motoruna yönlendiriliyor...")
            return

        print(f"🔬 Baskın Bileşenler: {', '.join(data['bileşenler'])}")
        print("-" * 60)
        print(f"{'Malzeme':<20} | {'Uyum Skoru':<12} | {'Bilimsel Dayanak'}")
        print("-" * 60)
        
        for p in data['eşleşmeler']:
            print(f"{p['malzeme']:<20} | %{p['skor']*100:<11.0f} | {p['neden']}")

if __name__ == "__main__":
    api = FlavorMapperAPI()
    api.get_pairings("Bitter Çikolata")
    api.get_pairings("Kuzu Eti")
    print("\n💡 AI Tavsiyesi: Mavi peynir & çikolata eşleşmesi için 'Sifon Mus' tekniğini (Phase 2/Cheatsheet) kullanın.")
