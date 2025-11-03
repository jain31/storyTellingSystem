import gradio as gr
import json
import os

USERS_DB = "users.json"

# -------------------- Setup --------------------
if not os.path.exists(USERS_DB):
    with open(USERS_DB, "w") as f:
        json.dump({}, f)

# -------------------- Functions --------------------
def signup(username, email, password):
    with open(USERS_DB, "r") as f:
        users = json.load(f)

    if username in users:
        return "❌ Username already exists!", username, gr.update(visible=False)

    users[username] = {"email": email, "password": password}
    with open(USERS_DB, "w") as f:
        json.dump(users, f)

    return f"✅ Sign Up Successful for {username}!", username, gr.update(visible=True)


def login(username, password):
    with open(USERS_DB, "r") as f:
        users = json.load(f)

    if username not in users:
        return "❌ Username not found!", None, gr.update(visible=False)
    if users[username]["password"] != password:
        return "❌ Incorrect password!", None, gr.update(visible=False)

    return f"✅ Login Successful for {username}!", username, gr.update(visible=True)


# -------------------- Gradio Interface --------------------
with gr.Blocks() as auth_page:
    gr.Markdown("## 🔐 Welcome to Smart Visual Storytelling App")

    user_state = gr.State()

    with gr.Row():
        # --- Sign Up Section ---
        with gr.Column():
            gr.Markdown("### 📝 Sign Up")
            uname_signup = gr.Textbox(label="Username")
            email_signup = gr.Textbox(label="Email")
            pwd_signup = gr.Textbox(label="Password", type="password")
            signup_btn = gr.Button("Sign Up")
            signup_output = gr.Label()

        # --- Login Section ---
        with gr.Column():
            gr.Markdown("### 🔑 Login")
            uname_login = gr.Textbox(label="Username")
            pwd_login = gr.Textbox(label="Password", type="password")
            login_btn = gr.Button("Login")
            login_output = gr.Label()

    # --- "Next Page" Navigation Button ---
    next_page_btn = gr.Button("➡️ Go to Page 2: Introduction", visible=False)
    success_msg = gr.Label()

    # --- Actions ---
    signup_btn.click(signup, inputs=[uname_signup, email_signup, pwd_signup],
                     outputs=[signup_output, user_state, next_page_btn])
    login_btn.click(login, inputs=[uname_login, pwd_login],
                    outputs=[login_output, user_state, next_page_btn])

    # --- Navigation Action (Simulated Page Change) ---
    def go_to_intro(user):
        if user:
            return f"Welcome {user}! Please click the 'Introduction' tab above 👆"
        else:
            return "⚠️ Please login first!"

    next_page_btn.click(go_to_intro, inputs=user_state, outputs=success_msg)

if __name__ == "__main__":
    auth_page.launch()
