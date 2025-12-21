class SustainabilityScorer:
    def __init__(self):
        self.metrics = {
            "local_sourcing": 0.35, # %35 ağırlık
            "waste_reduction": 0.40, # %40 ağırlık
            "energy_efficiency": 0.25 # %25 ağırlık
        }

    def calculate_esg_score(self, data):
        """
        Mutfak operasyonu için ESG (Sürdürülebilirlik) skoru hesaplar.
        data: {'local_ratio': 0.8, 'waste_index': 0.1, 'energy_index': 0.3}
        """
        print(f"\n" + "🌟" * 25)
        print("   CHEF-PROMPT ZENITH: SÜRDÜRÜLEBİLİRLİK SKORU")
        print("🌟" * 25)
        
        # Yerellik Skoru (0-100)
        local_score = data['local_ratio'] * 100
        # Atık Skoru (Atık azaldıkça skor artar: 1 - index)
        waste_score = (1 - data['waste_index']) * 100
        # Enerji Skoru (Enerji verimliliği geliştikçe skor artar)
        energy_score = (1 - data['energy_index']) * 100

        total_score = (local_score * self.metrics['local_sourcing'] +
                       waste_score * self.metrics['waste_reduction'] +
                       energy_score * self.metrics['energy_efficiency'])

        print(f"{'Metrik':<20} | {'Ham Veri':<10} | {'Skor':<10}")
        print("-" * 45)
        print(f"{'Lokal Tedarik':<20} | %{data['local_ratio']*100:<9.0f} | {local_score:>8.1f}")
        print(f"{'Atık Minimizasyonu':<20} | %{(1-data['waste_index'])*100:<9.0f} | {waste_score:>8.1f}")
        print(f"{'Enerji Tasarrufu':<20} | %{(1-data['energy_index'])*100:<9.0f} | {energy_score:>8.1f}")
        print("-" * 45)
        print(f"{'TOPLAM ZENITH ESG SKORU':<32} | {total_score:>8.1f}")
        print("-" * 45)

        if total_score > 85:
            print("🏆 STATUS: ZENITH CERTIFIED (Dünya Klası Sürdürülebilirlik)")
        elif total_score > 60:
            print("🥈 STATUS: GREEN COMMANDER (Güçlü Eko-Performans)")
        else:
            print("🚨 STATUS: CARBON RISK (İyileştirme Gerekiyor)")

if __name__ == "__main__":
    scorer = SustainabilityScorer()
    # Örnek Mutfak Verisi: Yüksek yerellik, düşük atık, orta enerji
    mock_kitchen = {
        'local_ratio': 0.85, # Tedarikçilerin %85'i 50km çapında
        'waste_index': 0.05, # %5 gıda israfı
        'energy_index': 0.20  # %20 enerji tasarrufu potansiyeli (iyileştirilebilir)
    }
    scorer.calculate_esg_score(mock_kitchen)
