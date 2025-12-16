"""
Collects inputs from user
Sends it to the LLM as input

Inputs:
Story Title
Theme
style

"""


class userinput:
    """
    Docstring for userinput
    Inputs:
        Story Title
        Theme
        Style
    """

    def __init__(self):
        self.title = ''
        self.theme = ''
        self.style = ''
        self.translation = ''
        self.translation_language = ''
        self._collect_user_input()

    def _collect_user_input(self):
        """
        Docstring for collect_user_input
        
        Params : self.title, self.theme, self.style
        Mandatory Params: self.title, self.theme, self.style
        """
        self.title = input("Enter Story Title: ")
        self.theme = input("Enter Story Theme: ")
        self.style = input("Enter Story Style: ")
        self.translation = input("Is translation required: ")
        if self.translation:
            self.translation_language = input("Translation Language: ")

        self._validate_user_input()

    def _validate_user_input(self):
        """
        Validates Input Parameter value
        
        Exception: ValueError
        """

        try:
            if not self.title.strip():
                raise ValueError("Title Value should not be empty")
            
            if not self.theme.strip():
                raise ValueError("Theme Value should not be empty")
            
            if not self.style.strip():
                raise ValueError("Style Value should not be empty")
            
        except Exception as e:
            print(e)

