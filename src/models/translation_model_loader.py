from mlx_lm import load
import yaml
from pathlib import Path


class TranslationModelLoader:
    def __init__(self, config_path= 'config/config.yaml'):
        """
        Initialising parameters here.
        Requirements ----> config.yaml which contains model path information
        """
        try:
            with open(config_path, 'r') as f:
                self.config = yaml.safe_load(f)

            self.translation_model_path = Path(self.config['model']['translation_model_name'])
            
        except Exception as e:
            print(e)

        self._check_model_path()

    def _check_model_path(self):
        """
        Check the model path here if it exists or not
        Exception ---> Raise ModelError if path exists not found
        """

        try:
            if not self.translation_model_path.exists():
                raise Exception(f"Model path not found")

        except Exception as e:
            print(e) 

        self._load_model()

    def _load_model(self):
        """
        Loading the model and tokenisor here
        
        Returns model containing lora weights and tokenisor
        """

        try:
            self.translation_model, self.translation_tokenisor = load(self.translation_model_path)
            print("Model and Tokenisor loaded successfully")

        except Exception as e:
            print(f"Error loading the model and tokenisor: {e}")



        
        