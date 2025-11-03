import gradio as gr
import page1_authentication
import page2_introduction
import page3_upload
import page4_thinking
import page5_preview
import page6_final_output

with gr.Blocks(title="🎨 Smart Visual Storytelling") as app:
    gr.Markdown("# 🎨 Smart Visual Storytelling System")

    # Shared states for all pages
    user_state = gr.State()
    uploaded_paths_state = gr.State()
    processed_paths_state = gr.State()
    confirmed_paths_state = gr.State()
    captions_state = gr.State()

    # Tabs connection
    with gr.Tab("1️⃣ Sign Up / Login"):
        page1_authentication.auth_page.render()
    with gr.Tab("2️⃣ Introduction"):
        page2_introduction.intro_page.render()
    with gr.Tab("3️⃣ Upload Images"):
        page3_upload.upload_page.render()
    with gr.Tab("4️⃣ Thinking"):
        page4_thinking.thinking_page.render()
    with gr.Tab("5️⃣ Preview"):
        page5_preview.preview_page.render()
    with gr.Tab("6️⃣ Final Output"):
        page6_final_output.final_page.render()

if __name__ == "__main__":
    app.launch()
