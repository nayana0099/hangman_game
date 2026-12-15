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