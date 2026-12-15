import random 

words = ["apple","banana","orange","grapes","papaya"]

word = random.choice(words)
guessed = []
wrong_guess = 0
max_guessing = 6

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
            """]
            
print("Welcome To Hangman!")
print("Hint: The word is a Fruit.")

while wrong_guess < max_guessing:
    
    display = ""
    
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
        
    print(hangman[wrong_guess])
    print("word: ", display)
            