from src.input.preprocess_input import processing
from src.input.user_input import userinput
from src.models.story_model_loader import ModelLoader
from src.models.translation_model_loader import TranslationModelLoader
from mlx_lm import generate
import gc


def main():
    """ Main Execution """

    try:
        ### Loading Model and Tokenisor
        print("Loading model and tokenisor")
        model_loader = ModelLoader()
        print("Model and Tokenisor loaded successfully")

        ### Collect userinput

        user_input = userinput()
        print("User input collected successfully")

        ### Process userinput
        preprocess = processing(
            style=user_input.style,
            theme=user_input.theme,
            title=user_input.title,

        )

        print("User inputs has been preprocessed successfully")

        ### Predict Model Prediction

        print("Model generation Starting")
        output = generate(model_loader.story_model,
                          model_loader.story_tokenisor,
                          preprocess.processed_input,
                          max_tokens= 500 )
        print("Model Generation completed successfully")

        print(f"Model Generated Output:\n\n{output}")
        del model_loader
        gc.collect()
        
        if user_input.translation_language:
            translation_prompt = f"###Human: {output} ###Assistant: "
            translation_model_loader = TranslationModelLoader()
            translation_output = generate(
                translation_model_loader.translation_model,
                translation_model_loader.translation_tokenisor,
                prompt=translation_prompt,
                max_tokens = 500
            )

            print(f"Translated Output: {translation_output}")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()





