import random 

words = ["apple","banana","orange","grapes","papaya"]

word = random.choice(words)
guessed = []
wrong_guess = 0
max_guessing = 7

hangman = [
    """
    -----------
      |       |
              |
              |
              |
              |
     """,
    """
    -----------
      |       |
      o       |
              |
              |
              |
     """,
     """
     -----------
       |       |
       o       |
      /        |
               |
               |
      """,
      """
      -----------
        |       |
        o       |
       /|       |
                |
                |
       """,
       """
       -----------
         |       |
         o       |
        /|\      |
                 |
                 |
        """,
        """
        -----------
          |       |
          o       |
         /|\      |
         /        |
                  |
         """,
         """
         -----------
           |       |
           o       |
          /|\      |
          /\       |
                   |
          """]