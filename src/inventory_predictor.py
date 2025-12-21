import datetime

class InventoryPredictor:
    def __init__(self):
        # Örnek geçmiş tüketim verileri (kg bazında günlük ortalama)
        self.historical_usage = {
            "Un": 15.0,
            "Yumurta": 120, # Adet
            "Zeytinyağı": 2.5,
            "Somon": 8.0,
            "Domates": 12.0
        }
        
    def predict_reorder(self, current_stock):
        """
        Mevcut stok durumuna göre yeniden sipariş ve tükenme tahmini yapar.
        """
        print(f"\n--- [Chef-Prompt AI] Tahminleme & Envanter Raporu ({datetime.date.today()}) ---")
        print(f"{'Malzeme':<15} | {'Mevcut':<10} | {'Günlük Tük.':<12} | {'Kalan Gün':<10} | {'Durum'}")
        print("-" * 70)
        
        for item, stock in current_stock.items():
            usage = self.historical_usage.get(item, 0)
            if usage > 0:
                days_left = stock / usage
                status = "✅ YETERLİ"
                if days_left < 2:
                    status = "🚨 KRİTİK"
                elif days_left < 4:
                    status = "⚠️ SİPARİŞ VER"
                
                print(f"{item:<15} | {stock:<10} | {usage:<12} | {days_left:<10.1f} | {status}")
            else:
                print(f"{item:<15} | {stock:<10} | {'Veri Yok':<12} | {'-':<10} | {'-'}")

if __name__ == "__main__":
    predictor = InventoryPredictor()
    # Örnek mevcut stok verileri
    current_inventory = {
        "Un": 25.0,
        "Yumurta": 150,
        "Zeytinyağı": 12.0,
        "Somon": 5.0,
        "Domates": 80.0
    }
    predictor.predict_reorder(current_inventory)
    print("\n💡 AI Notu: Somon stoğu kritik düzeyde. Tedarikçi 'Sea-Fresh' ile iletişime geçilmesi önerilir.")
