# Multimodal Storyboard Creator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

An AI-powered application that transforms a simple text prompt and a collection of visual assets (images) into a structured, multi-panel storyboard. This project leverages the multimodal capabilities of Google's Gemini 1.5 Pro and the powerful graph-based orchestration of LangGraph.

***

### ✨ Features

-   **Multimodal Input:** Accepts both text prompts and multiple image uploads as context.
-   **AI-Powered Vision:** Uses Gemini 1.5 Pro to analyze and understand the content of the uploaded images.
-   **Narrative Generation:** Intelligently breaks down a user's story prompt into sequential, logical panels.
-   **Dynamic Visuals:** Assigns the user's images to the relevant storyboard panels to create a visual narrative.
-   **Structured Output:** Generates a clean, easy-to-read storyboard format.

### ⚙️ How It Works

The project is built around a stateful graph managed by LangGraph. The workflow is as follows:

1.  **Input:** The user uploads images and provides a text prompt to the Gradio UI.
2.  **Image Analysis Node:** The graph's first node receives the images. It iterates through each one, calling the Gemini 1.5 Pro vision model to generate a text description for each image (e.g., "a knight in shining armor," "a dark and spooky forest").
3.  **Story Generation Node:** This node receives the user's prompt and the AI-generated image descriptions. It makes a single, powerful call to Gemini, instructing it to act as a storyboard director and break the prompt into panels, assigning the correct assets to each panel.
4.  **Output:** The final structured data is passed to the Gradio UI, which renders it into a clean and readable storyboard for the user.

### 🛠️ Tech Stack & Components

-   **LLM:** Google Gemini 1.5 Pro (for vision and text generation)
-   **Orchestration:** LangChain & LangGraph (to manage the stateful workflow)
-   **UI:** Gradio (for a fast, interactive web interface)
-   **Language:** Python

### 🚀 Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/multimodal-storyboard-creator.git
    cd multimodal-storyboard-creator
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    -   Copy the example `.env.example` file to a new `.env` file.
    -   Add your Google API key to the `.env` file.
    ```
    GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    ```

5.  **Run the application:**
    Run the app as a module from the project's root directory. This is necessary for the relative imports to work correctly.
    ```bash
    python -m src.app
    ```
    Open your browser and navigate to the local URL provided by Gradio.

### ✅ Project Roadmap (To-Do)

#### Phase 1: Core Functionality (MVP)
-   [x] Set up project structure and Git repository.
-   [ ] Implement the Gradio UI for image uploads and text input.
-   [ ] Build the `image_analyzer` node to call the Gemini vision model.
-   [ ] Build the `story_generator` node.
-   [ ] Create the basic LangGraph workflow connecting the nodes.
-   [ ] Render the output as simple text in the UI.

#### Phase 2: Enhancements
-   [ ] Improve the UI to render the storyboard in a more visual, panel-based format.
-   [ ] Add support for more image file types.
-   [ ] Implement error handling for API calls and file uploads.
-   [ ] Create a simple caching mechanism for image descriptions.

#### Phase 3: Advanced Features
-   [ ] Add a "Text-to-Image" feature where the AI can generate an asset if it's missing.
-   [ ] Allow users to edit the generated text for each panel.
-   [ ] Implement a "human-in-the-loop" node to allow for corrections and re-generation of specific panels.
-   [ ] Deploy the application to Hugging Face Spaces or Gradio Hub.

### 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/your-username/multimodal-storyboard-creator/issues).

### 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
