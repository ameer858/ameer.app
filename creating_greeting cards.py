import streamlit as st
from PIL import Image
import io

# --- Streamlit App Configuration ---
st.set_page_config(
    page_title="Personalized Photo & Name App",
    layout="centered",
    initial_sidebar_state="auto"
)

# --- Custom Functions ---

def create_greeting_card(user_name, uploaded_file):
    """
    Displays the personalized greeting card section.
    """
    st.markdown("---")
    st.subheader(f"✨ Personalized Card for {user_name} ✨")
    
    # Card container using Streamlit's container feature for styling
    with st.container(border=True):
        st.write(f"### Hello, {user_name}!")
        st.write("Welcome to your interactive Streamlit profile demo!")

        if uploaded_file is not None:
            # Display the uploaded image
            try:
                # Open the image using PIL
                image = Image.open(uploaded_file)
                
                # Center the image and display it
                col_img_1, col_img_2, col_img_3 = st.columns([1, 4, 1])
                with col_img_2:
                    st.image(
                        image, 
                        caption=f"Your photo, {user_name}.",
                        use_column_width=True
                    )
                
                st.write("\n") # Add spacing
                st.success("Image successfully displayed!")
                
            except Exception as e:
                st.error(f"Error loading image: {e}")
        else:
            st.warning("Please upload a photo in the sidebar to see it displayed here.")
        
        st.markdown(
            """
            *This is just a simple example of how you can combine user inputs (text) 
            and file uploads (image) in a single Streamlit application.*
            """
        )

# --- Main Application Logic ---

st.title("📸 Fun Profile Demo App")

st.info("Use the sidebar controls to personalize your greeting card.")

# 1. Sidebar Inputs
st.sidebar.header("Your Personal Details")

# Input 1: User Name
default_name = "Streamlit Enthusiast"
name_input = st.sidebar.text_input(
    'Enter your name:', 
    default_name
)

# Input 2: File Uploader
uploaded_file = st.sidebar.file_uploader(
    "Upload your photo (JPG, PNG)", 
    type=['png', 'jpg', 'jpeg'],
    help="Upload an image file to display on your card."
)

st.sidebar.markdown("---")
st.sidebar.write("Hit the button below to generate the card!")

# 2. Card Generation Button
# The app re-runs every time an input changes, but we use a button 
# to make the 'card creation' feel like a distinct action.
if st.button("Generate Card"):
    if name_input and name_input.strip() != "":
        create_greeting_card(name_input, uploaded_file)
    else:
        st.error("Please enter a name to generate the card.")
else:
    # Initial state or after inputs change without hitting the button
    st.info("Enter your details and click 'Generate Card' to see the result!")
    
st.markdown("---")
st.caption("Developed using Streamlit for fast application prototyping.")

# --- Practice Tips ---
st.subheader("💡 Practice Tips")
st.markdown(
    """
    To practice further, try modifying the code to:
    1.  **Add a Color Picker:** Use `st.sidebar.color_picker()` and apply the selected color to the `subheader` text using Markdown/HTML formatting.
    2.  **Use Tabs:** Separate the input form and the greeting card display into two different tabs using `st.tabs()`.
    3.  **Display Metadata:** If an image is uploaded, use the `uploaded_file` object's attributes (like `size` or `type`) to display information about the file next to the image.
    """
)
