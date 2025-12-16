from mlx_lm import load
import yaml
from pathlib import Path
import mlx.core as mx

if not mx.metal.is_available():
    raise RuntimeError("Metal (GPU) is not available on this system")

mx.set_default_device(mx.Device(mx.DeviceType.gpu, 0))


class ModelLoader:
    def __init__(self, config_path= 'config/config.yaml'):
        """
        Initialising parameters here.
        Requirements ----> config.yaml which contains model path information
        """
        try:
            with open(config_path, 'r') as f:
                self.config = yaml.safe_load(f)

            self.story_model_path = Path(self.config['model']['story_model_name'])
            
        except Exception as e:
            print(e)

        self._check_model_path()

    def _check_model_path(self):
        """
        Check the model path here if it exists or not
        Exception ---> Raise ModelError if path exists not found
        """

        try:
            if not self.story_model_path.exists():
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
            self.story_model, self.story_tokenisor = load(self.story_model_path)
            print("Model and Tokenisor loaded successfully")

        except Exception as e:
            print(f"Error loading the model and tokenisor: {e}")



        
        