from enemy import emeny

class baby_elf(emeny):
    def cry():
        print(" wahh wahhh")

    def take_damage(self, damage):
        print( "why are tou attacking me")
        return super().take_damage(damage)