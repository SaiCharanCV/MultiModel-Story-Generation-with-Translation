# 📘 Story Generator using Metallama Finetune

An AI-powered story generation application that leverages fine-tuned Metallama language models to create compelling narratives based on user inputs.

## Overview

This project implements an intelligent storytelling system that generates creative stories using fine-tuned Metallama models. The application supports:
- **Story Generation**: Creates original stories based on user-provided title, theme, and writing style
- **Multi-language Translation**: Optionally translates generated stories into different languages
- **GPU Acceleration**: Utilizes Apple Metal GPU for optimized performance on macOS
- **Streamlit Web Interface**: Provides an interactive web-based UI for easy story generation
- **CLI Interface**: Command-line interface for programmatic story generation

## Features

### Core Functionality
- **Story Generation**: Generate unique stories by specifying:
  - Story Title
  - Theme (Adventure, Romance, Sci-fi, etc.)
  - Writing Style (Formal, Creative, Humorous, etc.)

- **Automatic Translation**: Optionally translate generated stories to any supported language

- **GPU Optimization**: Leverages Apple Metal GPU for faster inference

- **Memory Management**: Efficient model loading and garbage collection

## Architecture

### Project Structure
```
├── app.py                          # Streamlit web interface
├── main.py                         # CLI entry point
├── config/
│   └── config.yaml                # Configuration file
├── Metallama_Finetune_alcama_Q8/   # Story generation model
└── src/
    ├── input/
    │   ├── user_input.py          # Collects user inputs
    │   └── preprocess_input.py     # Preprocesses inputs for model
    └── models/
        ├── story_model_loader.py   # Loads story generation model
        └── translation_model_loader.py # Loads translation model
```

### Components

1. **User Input Module** (`src/input/user_input.py`)
   - Collects story parameters from user
   - Validates input parameters
   - Handles translation language selection

2. **Preprocessing Module** (`src/input/preprocess_input.py`)
   - Formats user inputs into model-expected format
   - Converts inputs to: `###Human: <title> <theme> <style> ###Assistant:`

3. **Model Loaders** (`src/models/`)
   - `story_model_loader.py`: Loads fine-tuned story generation model
   - `translation_model_loader.py`: Loads translation model
   - Manages GPU device allocation
   - Handles model path validation

4. **Interfaces**
   - `app.py`: Streamlit web application with interactive UI
   - `main.py`: CLI-based interface for command-line usage

## Models

### Story Generation Model
- **Model**: Metallama (Fine-tuned)
- **Format**: SafeTensors (Quantized Q8)
- **Optimization**: LoRA (Low-Rank Adaptation) weights

### Translation Model
- **Model**: Metallama (Fine-tuned for translation)
- **Format**: SafeTensors (Quantized Q8)

## Requirements

- Python 3.8+
- MLX ML framework
- Streamlit (for web interface)
- PyYAML (for configuration)
- Apple Metal GPU support (macOS)

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install mlx-lm streamlit pyyaml
   ```

3. Configure the model paths in `config/config.yaml`

## Usage

### Web Interface (Recommended)
```bash
streamlit run app.py
```
Access the interface at `http://localhost:8501`

### Command Line
```bash
python main.py
```

Follow the prompts to:
1. Enter story title
2. Enter story theme
3. Enter writing style
4. Specify translation language (optional)

## Configuration

Edit `config/config.yaml` to specify:
- Story generation model path
- Translation model path
- Other model-specific parameters

## Output

The application generates:
1. **Generated Story**: Original AI-created narrative based on inputs
2. **Translated Story**: (Optional) Translation of the generated story

## Performance

- GPU Acceleration: Utilizes Apple Metal GPU for faster inference
- Max Tokens: Default 500 tokens per generation (configurable)
- Memory Management: Automatic cleanup of loaded models after generation

## Limitations & Notes

⚠️ **Model Storage**: Due to storage constraints, the fine-tuned models used in this project are stored in a personal Google Drive. 

If you need access to the models or have any questions, please contact:
📧 **Email**: saicharancv17@gmail.com

## Error Handling

The application includes comprehensive error handling for:
- Missing model files
- Invalid GPU availability
- Invalid user inputs
- Model loading failures

## Future Enhancements

- Support for additional languages
- Custom story parameters (length, tone, etc.)
- Story generation history/caching
- Multi-user support
- API endpoint for programmatic access

## License

[Add your license here]

## Contact

For questions, issues, or model access requests:
📧 **Email**: saicharancv17@gmail.com
