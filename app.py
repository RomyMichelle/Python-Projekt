import streamlit as st

st.set_page_config(
    page_title="RE:BOARD",
    
    layout="wide"
)

st.title("RE:BOARD")
st.subheader("Digital reuse of cardboard scraps for model making")

st.write(
    """
    RE:BOARD is a web-based tool for reusing leftover cardboard in architectural model making.
    Upload a photograph of your cardboard scraps, detect their outlines and dimensions,
    and prepare them for a material-efficient cutting layout.
    """
)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 1. Capture")
    st.write("Photograph your cardboard scraps on a cutting mat with a visible metric grid.")

with col2:
    st.markdown("### 2. Detect")
    st.write("Upload the image and identify the cardboard outlines and real dimensions.")

with col3:
    st.markdown("### 3. Reuse")
    st.write("Generate model parts and optimize their arrangement for minimal material waste.")

st.divider()

with st.expander("What do I need before uploading?"):
    st.write(
        """
        - Cardboard scraps  
        - A smartphone  
        - A cutting mat with a visible cm/mm grid  
        - A top-down photo with even lighting  
        
        For accurate measurements, place the cardboard on the cutting mat
        and photograph it as straight from above as possible.
        """
    )

st.markdown("## Upload your material")

left, right = st.columns([2, 1])

with left:
    foto = st.file_uploader(
        "Upload a photo of your cardboard scraps",
        type=["jpg", "jpeg", "png"]
    )

with right:
    massstab = st.selectbox(
        "Model scale",
        ["1:50", "1:100", "1:200"]
    )

    methode = st.selectbox(
        "Capture method",
        ["Photo on cutting mat", "Scanned image", "Other"]
    )

st.divider()

if foto is not None:
    st.markdown("## Preview")
    st.image(foto, caption="Uploaded cardboard scrap photo", use_container_width=True)

    st.info(
        f"Selected scale: {massstab} | Capture method: {methode}"
    )

    st.success("The image was uploaded successfully. Next step: detect outlines and estimate dimensions.")
else:
    st.markdown("## No image uploaded yet")
    
st.write("Upload a cardboard photo to begin the analysis.")

