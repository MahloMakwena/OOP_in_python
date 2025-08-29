class Super_hero:#parent class and attributes
    def __init__(self,name,strength,level_up):
        self.name=name
        self.strength=strength
        self._level_up=level_up 

    def getLevel(self):#accessor method for encapsulated variable
        return self._level_up
    
    #mutator methods
    def set_level(self):
        self._level_up +=1
        print(f"{self.name} charged up to {self._level_up}")
    def move(self):
        print(f"{self.name} moves reluctantly" )
    
    def use_strength(self):
      print(f"{self.name} has strength of {self.strength}!")
    
#subclasses below:

class Flash(Super_hero):
  def move(self):
    print(f'{self.name} moves like a speed of light')

class Black_panther(Super_hero):
  def move(self):
    print(f'{self.name} can climb walls with claws')
class Superman(Super_hero):
   def move(self):
      print(f'{self.name} fly up in the sky')

#instantiating objects
superman=Superman("Clark Kent","Laser eyes and he can lift heavy objects",10)
flash=Flash("Berry Alan","Fastest man alive", 8)
black_panther=Black_panther("T'challa","speed, agility, accelerated healing and immunity to diseases and toxin",8)

# Hero's abilities
heroes = [superman, flash, black_panther]

for hero in heroes:
    hero.use_strength()
    hero.move()
    hero.set_level()
    print(f"Power level: {hero.getLevel()}\n")