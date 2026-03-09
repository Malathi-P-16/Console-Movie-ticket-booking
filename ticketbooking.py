movies = {
    1: {"name": "Inception", "price": 150},
    2: {"name": "Interstellar", "price": 180},
    3: {"name": "Avengers", "price": 200}
}

def show_movies():
    print("\n🎬 Available Movies")
    for key, movie in movies.items():
        print(f"{key}. {movie['name']} - ₹{movie['price']}")

def book_ticket():
    show_movies()
    choice = int(input("\nSelect movie number: "))

    if choice not in movies:
        print("❌ Invalid movie selection!")
        return

    tickets = int(input("Enter number of tickets: "))
    total_price = movies[choice]["price"] * tickets

    print("\n🎟 Booking Summary")
    print(f"Movie: {movies[choice]['name']}")
    print(f"Tickets: {tickets}")
    print(f"Total Amount: ₹{total_price}")

    confirm = input("Confirm booking? (yes/no): ").lower()
    if confirm == "yes":
        print("✅ Booking confirmed! Enjoy your movie 🍿")
    else:
        print("❌ Booking cancelled.")

def main_menu():
    print("\n===== Movie Ticket Booking =====")
    print("1. View Movies")
    print("2. Book Ticket")
    print("3. Exit")

while True:
    main_menu()
    option = input("Enter your choice: ")

    if option == "1":
        show_movies()
    elif option == "2":
        book_ticket()
    elif option == "3":
        print("👋 Thank you for using the app!")
        break
    else:
        print("❌ Invalid option, try again.")
