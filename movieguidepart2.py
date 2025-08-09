# Part 1: Create the file movies.txt with initial data
def create_file():
    with open("movies.txt", "w") as file:
        file.write("Cat on a Hot Tin Roof\n")
        file.write("On the Waterfront\n")
        file.write("Monty Python and the Holy Grail\n")

# Part 2: Display menu
def display_menu():
    print("\nMovie List Program")
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")

# Part 3: Load movies from file into a list
def load_movies():
    movies = []
    with open("movies.txt", "r") as file:
        for line in file:
            movies.append(line.strip())
    return movies

# Save movies from the list back into the file
def save_movies(movies):
    with open("movies.txt", "w") as file:
        for movie in movies:
            file.write(movie + "\n")

# Part 4: Display all movies
def list_movies(movies):
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")

# Add a movie
def add_movie(movies):
    title = input("Name: ")
    movies.append(title)
    save_movies(movies)
    print(f"'{title}' was added.\n")
    list_movies(movies)

# Delete a movie
def delete_movie(movies):
    try:
        number = int(input("Number: "))
        if 1 <= number <= len(movies):
            movie = movies.pop(number - 1)
            save_movies(movies)
            print(f"'{movie}' was deleted.\n")
            list_movies(movies)
        else:
            print("Invalid movie number.")
    except ValueError:
        print("Invalid input; please enter a number.")

# Main program loop
def main():
    create_file()
    movies = load_movies()
    display_menu()
    while True:
        command = input("\nCommand: ").lower()
        if command == "list":
            list_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")

if __name__ == "__main__":
    main()
