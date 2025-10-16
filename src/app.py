
import gradio as gr
import os
from typing import List

# Import the compiled LangGraph app
from storyboard_graph import app

def generate_storyboard(prompt: str, image_files: List[str]) -> str:
    """
    This function is called when the user clicks the 'Generate' button.
    It takes the user's prompt and uploaded files, invokes the LangGraph workflow,
    and formats the result as an HTML string for display.
    """
    # --- Input Validation ---
    if not prompt:
        return "<p style='color:red;'>Error: Please provide a story prompt.</p>"
    if not image_files:
        return "<p style='color:red;'>Error: Please upload at least one image asset.</p>"

    print("Inputs received. Starting storyboard generation...")
    
    # Create a mapping from original filename to its temporary path for easy lookup
    image_path_map = {os.path.basename(img): img for img in image_files}

    # --- Invoke the LangGraph App ---
    inputs = {"image_paths": list(image_path_map.values()), "user_prompt": prompt}
    final_state = app.invoke(inputs)

    # --- Format the Output as HTML ---
    story_panels = final_state.get("story_panels", [])
    if not story_panels or "Error" in story_panels[0].get("description", ""):
        return "<p style='color:red;'>An error occurred during storyboard generation. Please check the console for details.</p>"

    html_output = ""
    for panel in story_panels:
        panel_num = panel.get('panel_num', 'N/A')
        description = panel.get('description', 'No description provided.')
        assets = panel.get('assets', [])

        # Start panel div
        html_output += f'''<div style="border: 1px solid #ddd; border-radius: 10px; padding: 15px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
            <h3 style="margin-top: 0;">PANEL {panel_num}</h3>
            <p><strong>Description:</strong> {description}</p>
            <p><strong>Assets:</strong></p>
            <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        '''

        # Add images for the panel
        if not assets:
            html_output += "<p>No assets specified for this panel.</p>"
        else:
            for asset_name in assets:
                if asset_name in image_path_map:
                    # Gradio serves temporary files via /file=path
                    image_url = f"/file={image_path_map[asset_name]}"
                    html_output += f'''<div style="text-align: center;">
                        <img src="{image_url}" style="max-height: 150px; max-width: 150px; border-radius: 5px;">
                        <p style="font-size: 0.8em; margin-top: 5px;">{asset_name}</p>
                    </div>'''
                else:
                    html_output += f"<p>Asset not found: {asset_name}</p>"
        
        # Close panel div
        html_output += '''</div></div>'''
    
    print("Storyboard generation complete. HTML rendered.")
    return html_output

# --- Define the Gradio Interface ---
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("<h1>Multimodal Storyboard Creator</h1>")
    gr.Markdown("Upload your visual assets, write a story prompt, and let the AI create a storyboard for you.")

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("<h3>1. Upload Your Assets</h3>")
            image_uploads = gr.File(
                label="Upload Images",
                file_count="multiple",
                file_types=["image"],
            )
            
            # Add a gallery to display uploaded images
            gallery = gr.Gallery(label="Uploaded Assets", show_label=True, columns=4, height="auto")

            gr.Markdown("<h3>2. Write Your Prompt</h3>")
            prompt_input = gr.Textbox(label="Story Prompt", lines=4, placeholder="e.g., A knight enters a dark forest...")

            generate_btn = gr.Button("Generate Storyboard", variant="primary")

        with gr.Column(scale=2):
            gr.Markdown("<h3>3. Your Storyboard</h3>")
            # Use the HTML component for rich output
            storyboard_output = gr.HTML(label="Generated Storyboard")

    # --- Define UI Actions ---
    
    # When files are uploaded, update the gallery
    def update_gallery(files):
        return [file.name for file in files]

    image_uploads.upload(update_gallery, image_uploads, gallery)

    # When the button is clicked, run the main generation function
    generate_btn.click(
        fn=generate_storyboard,
        inputs=[prompt_input, image_uploads],
        outputs=storyboard_output
    )

# --- Launch the Application ---
if __name__ == "__main__":
    print("Launching Gradio App...")
    demo.launch()
