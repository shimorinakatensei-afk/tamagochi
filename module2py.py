import os
import json
import time

class Pet:
    
    def __init__(self, name, hunger, happiness, age=0, lastday=None):
        self.name = name
        self.hunger = hunger      
        self.happiness = happiness
        self.age = age

        if lastday is None:
            self.lastday = time.time()
        else:
            self.lastday = lastday
    
    def growup(self):
        currenttime = time.time()
        if currenttime - self.lastday >= 100:
            self.age += 1
            self.lastday = currenttime
            print(f"Happy Birthday {self.name}! Your pet now is {self.age} days old.")
            self.hunger += 5

    def feed(self):
        self.hunger -= 20
        if self.hunger < 0:
            self.hunger = 0
        print(f"\n🍖 {self.name} is eating: Nom-Nom-Nom")

    def play(self):
        self.happiness += 20
        self.hunger += 10
        
        if self.happiness > 100:
            self.happiness = 100
            
        print(f"\n⚽ {self.name} is playing with a ball.")

    def status(self):
        print("\n" + "=" * 20)
        print("Pet Statistics")
        print(f"Name:      {self.name}")
        print(f"Age:       {self.age} days")
        print(f"Hunger:    {self.hunger}/100")
        print(f"Happiness: {self.happiness}/100")
        print("=" * 20)

    def is_dead(self):
        if self.hunger >= 100:
            print(f"\n💀 Oh no! {self.name} has died of hunger!")
            return True
        return False

filename = "pet.json"

if os.path.exists(filename):
    with open(filename, "r") as f:
        data = json.load(f)
    my_pet = Pet(data["name"], data["hunger"], data["happiness"], data.get("age", 0), data.get("lastday", time.time()))
    print(f"Welcome back, {my_pet.name}!")
else:
    print("Hello and welcome to Cyber Tamagochi.")
    time.sleep(1.7)
    print("=" * 20)
    print("This game was made by OrdoGlobalis &InCo")
    print("Special Thanks for this developers for this Team!\nCEO: Roman Kim (mr.X)\nCoFounder &Main Researcher: Google - Gemini (PRO)")
    print("=" * 20)
    petname = input("Give a name for your future tamagochi: ")
    my_pet = Pet(petname, 50, 50)

while True:
    my_pet.growup()
    my_pet.status()
    
    if my_pet.is_dead():
        if os.path.exists(filename):
            os.remove(filename)
        break 
    print("1. Feed")
    print("2. Play")
    print("3. Save & Exit")
    
    select = input("Enter your choice: ").strip()

    if select == "1":
        my_pet.feed()
    
    elif select == "2":
        my_pet.play()    
    
    elif select == "3":
        save_data = {
            "name": my_pet.name,
            "Age": my_pet.age,
            "hunger": my_pet.hunger,
            "happiness": my_pet.happiness 
        }
        with open(filename, "w") as f:
            json.dump(save_data, f, indent=4)
        print("Game saved. See you later!")
        break 
        
    else:
        print("Wrong option")