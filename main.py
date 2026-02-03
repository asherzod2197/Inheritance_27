# 27. Sport zali og‘irliklari

class GymEquipment:
    def __init__(self, name, weight_kg):
        self.name = name           # mashq / jihoz nomi
        self.weight = weight_kg    # og‘irlik (kg)

    def total_weight(self):
        """Bu mashqda ishlatilgan og‘irlik (kg)"""
        return self.weight

    def __str__(self):
        return f"{self.name:14} | {self.weight:5} kg"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class Barbell(GymEquipment):
    def __str__(self):
        return f"🏋️‍♂️ Shtanga      → {self.weight:4} kg"


class Dumbbell(GymEquipment):
    def __str__(self):
        return f"🛎️ Gantel        → {self.weight:4} kg"


# Qo‘shimcha jihozlar uchun misol (foydali bo‘lishi mumkin)
class Kettlebell(GymEquipment):
    def __str__(self):
        return f"🔥 Gira          → {self.weight:4} kg"


# --------------------------------------------------
# Umumiy og‘irlikni chiqarish
# --------------------------------------------------

def show_gym_weights(equipments):
    print("\n" + "═" * 55)
    print("     SPORT ZALI — ISHLATILGAN OG‘IRLIKLAR     ".center(55))
    print("═" * 55)
    print("Mashq / Jihoz           Og‘irlik")
    print("─" * 55)

    total_kg = 0

    for eq in equipments:
        print(eq)
        total_kg += eq.total_weight()

    print("─" * 55)
    print(f"Jami ko‘tarilgan og‘irlik:          {total_kg:5} kg")
    print("═" * 55 + "\n")


# Test ma'lumotlari
mashqlar = [
    Barbell("Shtanga (bench press)", 80),
    Dumbbell("Gantel (yelka)", 16),
    Barbell("Deadlift", 120),
    Dumbbell("Biceps", 12),
    Kettlebell("Gira (swing)", 24),
    Barbell("Squat", 100),
]

show_gym_weights(mashqlar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol mashqlaringiz:\n")
misol_mashqlar = [
    Barbell("Shtanga", 50),
    Dumbbell("Gantel", 20),
]

show_gym_weights(misol_mashqlar)
