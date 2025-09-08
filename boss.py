from enemy import enemy
import random
class mean (enemy):
    def __init__(self, name, color):
        super().___init___(name)
        self.health = 100000000000
        self.attack_power = 10000000000
        self.color = color

    def firekick(self):
        return random.randint(200000,200000000)
    
    def attack(self):
        choice = random.choice([ "noemal", "friekick"])
        if choice == "firekick":
            return self.firekick()
    

    
        

        return self.attack_power