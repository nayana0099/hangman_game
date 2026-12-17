import random 

words = ["apple","banana","orange","grapes","papaya","mango","pineapple",
         "watermelon","strawberry","guava", "kiwi","peach","cherry","apricot",
         "blueberry","blackberry", "pomegranate","raspberry","lychee","dragonfruit",
         "starfruit","jackfruit","mulberry","pomelo"]

word = random.choice(words)
guessed = []
wrong_guess = 0
#max_guessing = 6

hangman = [
    """
    -----------
      |       |
              |
              |
              |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
              |
              |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
     /        |
              |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
     /|       |
              |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
     /|\      |
              |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
     /|\      |
     /        |
              |
    ===========
    """,
    """
    -----------
      |       |
      o       |
     /|\      |
     /\       |
              |
    ===========
    """
]
            
print("Welcome To Hangman!")
print("Hint: The word is a Fruit.")

while wrong_guess < len(word):
    
    display = ""
    
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
        
    print(hangman[wrong_guess])
    print("word:", display)
    
    if "_" not in display:
        print("Congrats! you won!")
        print("The Fruit Was:", word)
        break
    
    guess = input("Guess a Letter: ").lower()
    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
        continue
    
    if guess in guessed:
        print("you already guessed that letter.")
        continue
    
    guessed.append(guess)
    
    if guess in word:
        print("Correct!!")
    else:
        wrong_guess += 1
        print("Wrong!")
        
else:
    print(hangman[wrong_guess])
    print("Game Over (:_:)")
    print("The fruit was:", word)
    
    
             