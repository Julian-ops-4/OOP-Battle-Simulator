class Hero:
    """
    This is our hero blueprint.
    
    O=('-'Q)

    Attributes:
        name: The name of our adventurer.
        hp: The current health value.
        strength: The amount of damage the hero can deal.
        (Bonus) defence: A hero's ability to reduce incoming damage.
        (Bonus) special_ability: A unique ability the hero can use.
    """
    
    def __init__(self, name):
        self.name = name
        self.health = 100000000000000000000000000000000
        self.attack_power = 100000000000000000000000000
        #TODO Set the hero's attack power. Should it be more consistent than the goblin's?
    

    
        # TODO Implement the hero's attack logic. It could be stronger or more consistent than a goblin's.
    def attack(self):
        return (self.attack_power )
    
    def receive_damage(self, damage):
         self.health -= damage
         print(f"{self.name} takes {damage} damage. Health is now {self.health}.")
        # TODO Implement take_damage
        # TODO We should prevent health from going into the NEGATIVE
   
    #TODO define is_alive    
   