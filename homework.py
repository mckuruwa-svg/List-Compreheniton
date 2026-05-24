user_num = int(input("Enter a number: "))
odds_under = [i for i in range(user_num) if i % 2 != 0]
another_odds = [i for i in range(user_num, user_num + 10) if i % 2 != 0]
print(f"Odds under {user_num}:", odds_under)
print("Another list of odds:", another_odds)
fruits = ["apple", "banana", "cherry", "dragonfruit"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Original Fruits:", fruits)
print("Capitalized Fruits:", capitalized_fruits)
