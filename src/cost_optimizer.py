import json

def calculate_recipe_cost(ingredients):
    """
    Gelişmiş reçete maliyet hesaplayıcı.
    
    ingredients: list of dicts [{'name': 'Un', 'price_per_unit': 20, 'amount': 0.5, 'unit': 'kg'}, ...]
    """
    total_cost = 0
    print("\n" + "="*50)
    print("      CHEF-PROMPT REÇETE MALİYET ANALİZ RAPORU")
    print("="*50)
    print(f"{'Malzeme':<20} | {'Miktar':<10} | {'Birim Fiyat':<10} | {'Maliyet':<10}")
    print("-" * 55)

    for item in ingredients:
        cost = item['price_per_unit'] * item['amount']
        total_cost += cost
        print(f"{item['name']:<20} | {item['amount']:<10} | {item['price_per_unit']:<10} | {cost:>8.2f} TL")
    
    print("-" * 55)
    print(f"{'TOPLAM REÇETE MALİYETİ':<43} | {total_cost:>8.2f} TL")
    print("="*50)
    
    # Stratejik Optimizasyon Önerisi
    if total_cost > 150:
        print("\n[!] KRİTİK UYARI: Hedef maliyet eşiği aşıldı.")
        print("💡 Öneri: 'src/ingredient_substitutor.py' kullanarak daha uygun fiyatlı muadillere bakın.")
    elif 50 < total_cost <= 150:
        print("\n[i] BİLGİ: Maliyet dengeli. Yerel mevsimsel ürünlerle marjı %5 artırabilirsiniz.")
    else:
        print("\n[✓] ANALİZ: Düşük maliyetli, yüksek karlı reçete.")
    
    return total_cost

if __name__ == "__main__":
    # Örnek Reçete: Trüf Soslu El Yapımı Makarna
    sample_ingredients = [
        {'name': 'Un (Tip 00)', 'price_per_unit': 45.0, 'amount': 1.0, 'unit': 'kg'},
        {'name': 'Yumurta (Adet)', 'price_per_unit': 6.0, 'amount': 10, 'unit': 'adet'},
        {'name': 'Zeytinyağı', 'price_per_unit': 350.0, 'amount': 0.05, 'unit': 'lt'},
        {'name': 'Trüf Yağı', 'price_per_unit': 1200.0, 'amount': 0.01, 'unit': 'lt'}
    ]
    
    calculate_recipe_cost(sample_ingredients)
