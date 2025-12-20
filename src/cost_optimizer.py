import json

def calculate_recipe_cost(ingredients):
    """
    Basit bir reçete maliyet hesaplayıcı.
    
    ingredients: list of dicts [{'name': 'Un', 'price_per_kg': 20, 'amount_kg': 0.5}, ...]
    """
    total_cost = 0
    print("\n--- Reçete Maliyet Analizi (Chef-Prompt) ---")
    for item in ingredients:
        cost = item['price_per_kg'] * item['amount_kg']
        total_cost += cost
        print(f"[{item['name']}]: {item['amount_kg']} kg x {item['price_per_kg']} TL = {cost:.2f} TL")
    
    print("-" * 40)
    print(f"TOPLAM MALİYET: {total_cost:.2f} TL")
    
    # AI Optimizasyon Önerisi (Mockup)
    if total_cost > 100:
        print("\n[AI Önerisi]: Maliyet hedefinizin üzerinde. Yerel tedarikçilere yönelmeyi veya porsiyon boyutunu optimize etmeyi düşünün.")
    
    return total_cost

if __name__ == "__main__":
    # Örnek Reçete: Ev Yapımı Makarna
    sample_ingredients = [
        {'name': 'Un (Tip 00)', 'price_per_kg': 45.0, 'amount_kg': 1.0},
        {'name': 'Yumurta (Adet)', 'price_per_kg': 5.0, 'amount_kg': 10}, # 10 adet için basitleştirme
        {'name': 'Zeytinyağı', 'price_per_kg': 350.0, 'amount_kg': 0.05}
    ]
    
    # Not: Yumurta için kg bazlı fiyatlandırma yerine adet bazlı mantık eklenebilir. 
    # Bu POC sürümüdür.
    calculate_recipe_cost(sample_ingredients)
