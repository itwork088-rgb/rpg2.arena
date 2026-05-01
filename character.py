class Character:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage
        
    def attack(self, target):
         target.health -= self.damage 
         print(f"{self.name} атаковал {target.name} на {self.damage} урона")
        
    def get_info(self):
        return f"Имя: {self.name}, Здоровье: {self.health}, Урон: {self.damage}"
        
    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False
        
warrior = Character("Воин", 100, 20) 
if warrior.health > 0:
    print("Воин еще в строю и готов к битве")
else:
    print("Воин не смог выжить ")
