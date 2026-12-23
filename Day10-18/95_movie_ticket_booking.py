movies = {
    "1": "Action Movie",
    "2": "Comedy Movie",
    "3": "Drama Movie",
}

print("1. Action Movie")
print("2. Comedy Movie")
print("3. Drama Movie")

movie_choice = input("Select a movie: ")
quantity = int(input("Enter number of tickets: "))
seat_category = input("Enter seat category (Regular/Premium): ").strip().lower()

if movie_choice not in movies:
    print("Invalid movie selection.")
elif quantity <= 0:
    print("Ticket quantity must be greater than zero.")
elif seat_category not in ("regular", "premium"):
    print("Invalid seat category.")
else:
    price = 300 if seat_category == "regular" else 500
    total = price * quantity
    print(f"Movie: {movies[movie_choice]}")
    print(f"Seat category: {seat_category.title()}")
    print(f"Total amount: {total:.2f}")
