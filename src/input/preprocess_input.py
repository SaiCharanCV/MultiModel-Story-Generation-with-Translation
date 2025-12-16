"""
Preprocess the userinput in the model excepted format

Model Excepted input: ###Human <title> <theme> <style> ###Assistant

"""


class processing:
    def __init__(self,title,theme,style):
        self.processed_input = ''
        self.title = title
        self.theme = theme
        self.style = style
        self._preprocess_input()

    def _preprocess_input(self):
        try:
            self.processed_input = f"###Human: {self.title} {self.theme} {self.theme} ###Assistant: "
        except Exception as e:
            print(e)
