# creating database to save characters 
import sqlite3
game_db=sqlite3.connect('Adam_rpg.db')
game_worker=game_db.cursor()
game_worker.execute('CREATE TABLE IF NOT EXISTS players (name TEXT, hero_class TEXT, health REAL, level INTEGER)')
#creating game
health=10.0
level=1
avalible_class=['Mage','Warrior','Assassin']
#writing loop for classes
#prompt
print("Welcome to Adam's Rpg experience! Enjoy the game!!")
name=input("Enter your hero's name: ").capitalize()
while True:
    print(f"available classes: {avalible_class}")
    choice=input('Pick your class!: ').capitalize()
    if choice in avalible_class:
        hero_class=choice
        break
    else:
        print('That class does not exist. Please choose avalible class!')
print(f"You are level {level}")
print(f"You have {health} health")
#calling character
game_worker.execute('INSERT INTO players (name, hero_class, health, level ) VALUES (?,?,?,?)', (name, hero_class, health, level))
game_db.commit()
game_worker.execute('Select * FROM players ORDER BY ROWID DESC')
results=game_worker.fetchone()
print('Most reccent character')
print(results)