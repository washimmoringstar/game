import json

class Quest:
    def __init__(self, name, reward):
        self.name = name
        self.reward = reward
        self.completed = False

    def complete(self):
        self.completed = True
        return self.reward

# setup my hero
hero = {"name": "coder", "level": 1, "gold": 0}
quests = [
    Quest("slay the dragon", 100),
    Quest("rescue the princess", 150),
    Quest("find the lost sword", 200)
]

def save_game():
    data = {
        "hero": hero,
        "quests": [
            {"name": q.name, "reward": q.reward, "completed": q.completed}
            for q in quests
        ]
    }
    with open("savegame.txt", "w") as file:
        json.dump(data, file, indent=4)

def play():
    print("Welcome to the Adventure Game!")
    while True:
        print("\nChoose an action:")
        print("1. View Hero Stats")
        print("2. View Quests")
        print("3. Complete a Quest")
        print("4. Save Game")
        print("5. Exit Game")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            print(f"Hero Name: {hero['name']}, Level: {hero['level']}, Gold: {hero['gold']}")

        elif choice == '2':
            print("Available Quests:")
            for idx, q in enumerate(quests):
                status = "Completed" if q.completed else "Incomplete"
                print(f"{idx + 1}. {q.name} - Reward: {q.reward} Gold - Status: {status}")

        elif choice == '3':
            quest_num = int(input("Enter the quest number to complete: ")) - 1
            if 0 <= quest_num < len(quests):
                if not quests[quest_num].completed:
                    reward = quests[quest_num].complete()
                    hero['gold'] += reward
                    print(f"Quest '{quests[quest_num].name}' completed! You earned {reward} Gold.")
                else:
                    print("This quest has already been completed.")
            else:
                print("Invalid quest number.")

        elif choice == '4':
            save_game()
            print("Game saved successfully.")

        elif choice == '5':
            print("Exiting game. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

play()