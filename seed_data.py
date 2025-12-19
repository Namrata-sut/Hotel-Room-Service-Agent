from mongo import menu_collection

def seed_menu():
    if menu_collection.count_documents({}) == 0:
        menu_data = [
            {"item_id": "M1", "name": "Paneer Butter Masala", "vegetarian": True, "vegan": False, "allergens": ["dairy"], "available": True, "preptime": 25},
            {"item_id": "M2", "name": "Veg Clear Soup", "vegetarian": True, "vegan": True, "allergens": [], "available": True, "preptime": 10},
            {"item_id": "M3", "name": "Chicken Biryani", "vegetarian": False, "vegan": False, "allergens": [], "available": False, "preptime": 40},
            {"item_id": "M4", "name": "Dal Makhani", "vegetarian": True, "vegan": False, "allergens": ["dairy"], "available": True, "preptime": 20},
            {"item_id": "M5", "name": "Veg Biryani", "vegetarian": True, "vegan": True, "allergens": [], "available": True, "preptime": 35},
            {"item_id": "M6", "name": "Grilled Chicken", "vegetarian": False, "vegan": False, "allergens": [], "available": True, "preptime": 18}
        ]
        menu_collection.insert_many(menu_data)
        print("Menu seeded successfully!")
    else:
        print("Menu already exists.")

if __name__ == "__main__":
    seed_menu()
