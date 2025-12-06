def adventure_game():
    print("🌟 Welcome to 'Lost Temple Quest' 🌟")
    print("Your choices shape the story! Type exactly as shown.\n")
    
    # Player data
    inventory = []
    health = 100
    
    print("You wake up in a dark jungle. A ancient temple looms ahead.")
    choice = input("1. Enter temple  2. Search jungle: ").strip()
    
    if choice == "1":
        print("\n🗝️ You find a rusty key inside!")
        inventory.append("rusty key")
        health -= 10
    else:
        print("\n🐍 Snake bites you! -20 health")
        health -= 20
    
    print(f"Health: {health} | Inventory: {inventory}")
    
    # Room 2
    print("\nA locked door blocks your path.")
    if "rusty key" in inventory:
        choice = input("1. Use key  2. Break door: ").strip()
        if choice == "1":
            print("✅ Door opens! You proceed safely.")
        else:
            print("💥 Door breaks but trap springs! -30 health")
            health -= 30
    else:
        print("🚪 Door won't budge. Stuck!")
        return
    
    # Final chamber
    if health > 30:
        print("\n💎 You find the Golden Idol!")
        choice = input("1. Take treasure  2. Leave empty-handed: ").strip()
        if choice == "1":
            print("🎉 TREASURE ENDING! You win! 🏆")
        else:
            print("👋 WISE ENDING! You escape alive.")
    else:
        print("😵 You collapse. GAME OVER.")

if __name__ == "__main__":
    adventure_game()
    print("\n🔄 Replay? Run again!")
