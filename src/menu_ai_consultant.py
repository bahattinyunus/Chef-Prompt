import random

class MenuAIConsultant:
    def __init__(self):
        self.themes = {
            "Fine-Dining": {
                "starters": ["Truffle Infused Mushroom Veloute", "Scallops with Pea Puree", "Wagyu Carpaccio"],
                "mains": ["Sous-vide Duck Breast", "Lobster Thermidor", "Herb-Crusted Rack of Lamb"],
                "desserts": ["Deconstructed Lemon Tart", "Dark Chocolate Fondant with Gold Leaf", "Saffron Poached Pears"]
            },
            "Bistro": {
                "starters": ["French Onion Soup", "Goat Cheese Salad", "Escargot with Garlic Butter"],
                "mains": ["Steak Frites", "Duck Confit", "Bouillabaisse"],
                "desserts": ["Creme Brulee", "Profiteroles", "Tarte Tatin"]
            },
            "Street-Food": {
                "starters": ["Loaded Fries", "Tacos al Pastor", "Arancini Balls"],
                "mains": ["Gourmet Smash Burger", "Banh Mi", "Falafel Wrap"],
                "desserts": ["Churros with Dulce de Leche", "Fried Ice Cream", "Baklava Cheesecake"]
            }
        }

    def generate_menu(self, theme, budget_level):
        if theme not in self.themes:
            return f"Error: Theme '{theme}' not supported."

        menu = self.themes[theme]
        selected_starter = random.choice(menu["starters"])
        selected_main = random.choice(menu["mains"])
        selected_dessert = random.choice(menu["desserts"])

        print(f"\n--- [Chef-Prompt AI] {theme} Menü Danışmanlığı ---")
        print(f"Bütçe Seviyesi: {budget_level}")
        print("-" * 40)
        print(f"🥗 Başlangıç: {selected_starter}")
        print(f"🥩 Ana Yemek: {selected_main}")
        print(f"🍰 Tatlı    : {selected_dessert}")
        print("-" * 40)
        print("💡 AI Tavsiyesi: Bu menü için 'Umami Balance' şablonumuzu prompts/ klasöründen kullanın.")

if __name__ == "__main__":
    consultant = MenuAIConsultant()
    consultant.generate_menu("Fine-Dining", "Premium $$$")
    consultant.generate_menu("Street-Food", "Eco $$")
