# Complete program with all tasks

def task1():
    print("=== Task 1: Integer List Sum ===")
    numbers = input("Enter integers separated by spaces: ").split()
    numbers = [int(num) for num in numbers]
    total_sum = sum(numbers)
    print(f"Your list: {numbers}")
    print(f"Sum of all integers: {total_sum}")

def task2():
    print("\n=== Task 2: Favorite Books ===")
    favorite_books = (
        "To Kill a Mockingbird",
        "1984",
        "Pride and Prejudice",
        "The Great Gatsby",
        "Harry Potter"
    )
    print("My favorite books:")
    for book in favorite_books:
        print(book)

def task3():
    print("\n=== Task 3: Person Information ===")
    person = {}
    person['name'] = input("Enter your name: ")
    person['age'] = int(input("Enter your age: "))
    person['favorite_color'] = input("Enter your favorite color: ")
    print("\nPerson Information:")
    print(person)

def task4():
    print("\n=== Task 4: Common Elements in Sets ===")
    set1_input = input("Enter integers for first set (separated by spaces): ").split()
    set1 = set(int(num) for num in set1_input)
    
    set2_input = input("Enter integers for second set (separated by spaces): ").split()
    set2 = set(int(num) for num in set2_input)
    
    common_elements = set1.intersection(set2)
    print(f"Set 1: {set1}")
    print(f"Set 2: {set2}")
    print(f"Common elements: {common_elements}")

def task5():
    print("\n=== Task 5: Words with Odd Character Count ===")
    words_input = input("Enter words separated by spaces: ").split()
    words = [word for word in words_input]
    odd_length_words = [word for word in words if len(word) % 2 != 0]
    print(f"Original list: {words}")
    print(f"Words with odd number of characters: {odd_length_words}")

# Run all tasks
if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    task5()