import streamlit as st
import requests
import json
import time
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Raxs AI Content Moderation",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.main {padding-top:1rem;}
.block-container {padding-top:1rem;}
.result-box{
padding:15px;
border-radius:12px;
background:#1e1e1e;
border:1px solid #333;
}
.safe{
background:#0f5132;
padding:12px;
border-radius:10px;
color:white;
font-weight:bold;
}
.unsafe{
background:#842029;
padding:12px;
border-radius:10px;
color:white;
font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Raxs AI Content Moderation")
st.caption("Upload Your Content and Check is it Safe for Children To View Or Not")

with st.sidebar:
    st.header("5th Sem Project")

    st.text_input(
        "Team Members",
        "Nitin, Ritik, Radhika, Pawan",
        disabled=True
    )

    st.markdown("---")

    st.markdown("### 📖 User Manual")

    st.markdown("""
1. Select **Image** or **Video**.

2. Upload your content.

3. Click **Analyze**.

4. Wait for processing.

5. View the prediction.

6. Download the report if needed.
""")
tab1, tab2 = st.tabs(["🖼 Image", "🎥 Video"])

with tab1:
    img = st.file_uploader(
        "Upload Image",
        type=["jpg","jpeg","png"],
        key="img"
    )

    if img:
        c1,c2 = st.columns([1,1])
        with c1:
            st.image(img,use_container_width=True)

        if st.button("Analyze Image",use_container_width=True):
            with st.spinner("Analyzing..."):
                try:
                    files={"file":(img.name,img.getvalue(),img.type)}
                    r=requests.post(
                        backend+"/predict/image",
                        files=files,
                        timeout=120
                    )

                    if r.status_code!=200:
                        st.error(r.text)
                    else:
                        data=r.json()

                        with c2:
                            st.subheader("Prediction")

                            if data.get("is_nude"):
                                st.markdown(
                                    '<div class="unsafe">🚫 UNSAFE CONTENT</div>',
                                    unsafe_allow_html=True
                                )
                            else:
                                st.markdown(
                                    '<div class="safe">✅ SAFE CONTENT</div>',
                                    unsafe_allow_html=True
                                )

                            m1,m2,m3=st.columns(3)
                            m1.metric("Class",data.get("class"))
                            m2.metric("Confidence",
                                      f'{data.get("confidence",0):.2f}%')
                            m3.metric("Raw Score",
                                      round(data.get("prediction",0),4))

                            st.divider()

                            st.download_button(
                                "Download JSON",
                                json.dumps(data,indent=2),
                                file_name=f"image_report_{int(time.time())}.json",
                                mime="application/json"
                            )
                except Exception as e:
                    st.error(e)

with tab2:

    video=st.file_uploader(
        "Upload Video",
        type=["mp4","mov","avi","webm"],
        key="video"
    )

    if video:

        st.video(video)

        if st.button("Analyze Video",use_container_width=True):

            progress=st.progress(0)

            try:
                files={
                    "file":(
                        video.name,
                        video.getvalue(),
                        video.type
                    )
                }

                with st.spinner("Uploading and analyzing..."):
                    progress.progress(25)

                    r=requests.post(
                        backend+"/predict/video",
                        files=files,
                        timeout=600
                    )

                    progress.progress(100)

                if r.status_code!=200:
                    st.error(r.text)

                else:
                    data=r.json()

                    if data.get("is_nude"):
                        st.markdown(
                            '<div class="unsafe">🚫 VIDEO FLAGGED</div>',
                            unsafe_allow_html=True
                        )
                    else:
                        st.markdown(
                            '<div class="safe">✅ VIDEO SAFE</div>',
                            unsafe_allow_html=True
                        )

                    a,b,c,d=st.columns(4)

                    a.metric("Class",data.get("class"))
                    b.metric("Frames",
                             data.get("frames_analyzed",
                                      data.get("total_frames_analyzed",0)))
                    c.metric("Nude Frames",
                             data.get("nude_frames",0))
                    d.metric("Ratio",
                             f'{100*data.get("nude_ratio",0):.2f}%')

                    if "frame_predictions" in data:
                        st.subheader("Frame Analysis")
                        st.dataframe(data["frame_predictions"],
                                     use_container_width=True)

                    st.download_button(
                        "Download Report",
                        json.dumps(data,indent=2),
                        file_name=f"video_report_{int(time.time())}.json",
                        mime="application/json"
                    )

            except Exception as e:
                st.error(e)

st.divider()
st.warning("""
### ⚠️ Disclaimer

This application is a **college-level academic project** developed solely for educational and research purposes.

The AI predictions are generated using a trained machine learning model and **may not always be accurate**.

The results should not be considered as professional, legal, or ethical judgments.

The developers do not guarantee the correctness of predictions and are not responsible for decisions made based on the generated results.
""")

