import os

ENTRY = """One kilo of pizza, 120 g of protein: a thin wholemeal base (300 g flour, 200 g Greek yoghurt), 250 g chicken breast, 150 g low-fat mozzarella, 100 g turkey pepperoni, 200 g passata, spinach and mushrooms. The base is yoghurt dough, no rising, no oil; the toppings are lean protein, not lakes of cheese, so the kilo is mostly protein and vegetables, not fat. Bake 12 minutes at 240 C and it eats like a cheat meal while counting like a gym meal. Worth baking because it is a whole kilo you can finish, feel full, and still hit your protein target before dessert."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")

if __name__ == "__main__":
    main()
