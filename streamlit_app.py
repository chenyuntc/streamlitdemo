import streamlit as st
from streamlit_image_comparison import image_comparison

# set page config
st.set_page_config(page_title="Image-Comparison Example", layout="centered")

# render image-comparison
aa=image_comparison(
    img1="https://f005.backblazeb2.com/file/do-space-public/t/streamlit0.png",
    img2="https://f005.backblazeb2.com/file/do-space-public/t/streamlit1.png",
    
)

