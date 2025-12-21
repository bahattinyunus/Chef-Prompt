import json

def suggest_substitutes(ingredient_name):
    """
    Önerilen malzeme muadillerini döner.
    """
    data = {
        "Tereyağı": [
            {"alt": "Zeytinyağı", "ratio": "3/4", "note": "Daha sağlıklı, aromatik"},
            {"alt": "Hindistan Cevizi Yağı", "ratio": "1:1", "note": "Vegan, tatlılar için uygun"}
        ],
        "Yumurta": [
            {"alt": "Keten Tohumu Jeli", "ratio": "1 yk keten t.:3 yk su", "note": "Vegan, bağlayıcı"},
            {"alt": "Elma Püresi", "ratio": "1/4 bardak", "note": "Nemli kekler için"}
        ],
        "Süt": [
            {"alt": "Badem Sütü", "ratio": "1:1", "note": "Laktozsuz, hafif tatlı"},
            {"alt": "Yulaf Sütü", "ratio": "1:1", "note": "Krema kıvamı için ideal"}
        ],
        "Un (Buğday)": [
            {"alt": "Badem Unu", "ratio": "1:1", "note": "Glutensiz, yoğun doku"},
            {"alt": "Yulaf Unu", "ratio": "1:1", "note": "Daha fazla lif"}
        ]
    }

    print(f"\n--- [Chef-Prompt] Malzeme Muadil Asistanı: {ingredient_name} ---")
    
    found = False
    for key, substitutes in data.items():
        if key.lower() == ingredient_name.lower():
            found = True
            for sub in substitutes:
                print(f"✅ Alternatif: {sub['alt']}")
                print(f"   Oran: {sub['ratio']}")
                print(f"   Not: {sub['note']}\n")
    
    if not found:
        print("❌ Üzgünüz, bu malzeme için henüz bir muadil verisi yok. AI modülünü sorgulayabilirsiniz.")

if __name__ == "__main__":
    test_ingredients = ["Tereyağı", "Yumurta", "Bilmemne"]
    for ing in test_ingredients:
        suggest_substitutes(ing)
