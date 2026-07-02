import os
import time
import requests
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Image to Video AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Image to Video Converter")
st.write("Generate a short AI video from an image using Hugging Face.")

# Get HF Token
HF_TOKEN = os.getenv("HF_TOKEN")

if HF_TOKEN is None:
    st.warning("Please add HF_TOKEN in your Hugging Face Space Secrets.")
    st.stop()

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

# Current image-to-video model
API_URL = "https://router.huggingface.co/hf-inference/models/Lightricks/LTX-Video"

uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Generate Video"):

        with st.spinner("Generating video... This may take 1-3 minutes."):

            image_bytes = uploaded_file.getvalue()

            response = requests.post(
                API_URL,
                headers=headers,
                data=image_bytes,
                timeout=600
            )

            if response.status_code == 200:

                video_path = "generated_video.mp4"

                with open(video_path, "wb") as f:
                    f.write(response.content)

                st.success("Video generated successfully!")

                st.video(video_path)

                with open(video_path, "rb") as f:
                    st.download_button(
                        "⬇ Download Video",
                        f,
                        file_name="generated_video.mp4",
                        mime="video/mp4"
                    )

            else:

                st.error("Generation failed")

                try:
                    st.json(response.json())
                except:
                    st.text(response.text)

st.markdown("---")
st.caption("Powered by Hugging Face Inference API")