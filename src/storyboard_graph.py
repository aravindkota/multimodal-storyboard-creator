import os
import json
from typing import List, Dict, TypedDict

import google.generativeai as genai
from PIL import Image
from langgraph.graph import StateGraph, END

from config import GOOGLE_API_KEY

# --- 1. Configure the AI Model ---
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please set it in the .env file.")

genai.configure(api_key=GOOGLE_API_KEY)

# --- 2. Define Graph State ---

class GraphState(TypedDict):
    image_paths: List[str]
    user_prompt: str
    image_descriptions: Dict[str, str]
    story_panels: List[Dict[str, str]]

# --- 3. Define Graph Nodes ---

def image_analyzer_node(state: GraphState) -> GraphState:
    print("--- Running Image Analyzer Node ---")
    image_paths = state["image_paths"]
    descriptions = {}
    # Use the gemini-2.5-flash model as requested
    vision_model = genai.GenerativeModel('gemini-2.5-flash')

    for path in image_paths:
        print(f"Analyzing image: {os.path.basename(path)}")
        try:
            img = Image.open(path)
            prompt = ["Describe this image for a fantasy storyboard. What is it? What is its style?", img]
            response = vision_model.generate_content(prompt)
            descriptions[os.path.basename(path)] = response.text.strip()
        except Exception as e:
            print(f"Error analyzing image {path}: {e}")
            descriptions[os.path.basename(path)] = "Error analyzing image."

    return {"image_descriptions": descriptions}

def story_generator_node(state: GraphState) -> GraphState:
    print("--- Running Story Generator Node ---")
    user_prompt = state["user_prompt"]
    image_descriptions = state["image_descriptions"]

    # Configure the model to output JSON
    generation_config = genai.GenerationConfig(response_mime_type="application/json")
    # Use the gemini-2.5-flash model as requested
    text_model = genai.GenerativeModel('gemini-2.5-flash', generation_config=generation_config)

    asset_list = ""
    for name, desc in image_descriptions.items():
        asset_list += f"- {name}: {desc}\n"

    prompt = f"""You are a storyboard director. Your task is to create a 3-panel scene based on the user's prompt and the available visual assets.

    User Prompt: "{user_prompt}"

    Available Assets:
    {asset_list}
    
    Respond ONLY with a valid JSON array of objects. Each object must have three keys: 'panel_num' (an integer), 'description' (a string), and 'assets' (a list of strings, where each string is a filename from the Available Assets list).
    Do not include any other text, markdown, or explanations before or after the JSON.
    """

    try:
        response = text_model.generate_content(prompt)
        # Safely parse the JSON string
        generated_panels = json.loads(response.text)
    except (json.JSONDecodeError, Exception) as e:
        print(f"Error parsing model output: {e}")
        print(f"Raw model response: {response.text if 'response' in locals() else 'No response'}")
        generated_panels = [{"panel_num": 1, "description": "Error generating story. Could not parse model output.", "assets": []}]

    return {"story_panels": generated_panels}

# --- 4. Build the Graph ---

workflow = StateGraph(GraphState)
workflow.add_node("image_analyzer", image_analyzer_node)
workflow.add_node("story_generator", story_generator_node)
workflow.set_entry_point("image_analyzer")
workflow.add_edge("image_analyzer", "story_generator")
workflow.add_edge("story_generator", END)
app = workflow.compile()

print("Storyboard graph compiled with model name 'gemini-2.5-flash'.")
