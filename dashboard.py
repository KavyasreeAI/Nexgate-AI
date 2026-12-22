
import streamlit as st
import requests
import time
import html

st.set_page_config(page_title="NEXGATE AI", page_icon="🚀", layout="wide")

st.title("🚀 NEXGATE AI")
st.subheader("Universal Multi-Provider LLM Gateway")
st.caption("One Gateway. Multiple AI Models.")

st.info("Current working provider: Google Gemini")

api_key = st.text_input("Gemini API Key", type="password")
model = "gemini-3.5-flash-lite"

prompt = st.text_area(
    "Enter your prompt",
    placeholder="Explain Artificial Intelligence..."
)

if st.button("Generate AI Response", type="primary"):
    if not api_key or not prompt.strip():
        st.warning("Enter your API key and prompt.")
    else:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            + model + ":generateContent"
        )

        with st.spinner("NEXGATE AI is processing..."):
            started = time.time()
            result = None

            for attempt in range(3):
                try:
                    response = requests.post(
                        url,
                        params={"key": api_key},
                        json={
                            "contents": [
                                {"parts": [{"text": prompt}]}
                            ]
                        },
                        timeout=90
                    )

                    if response.ok:
                        result = response.json()
                        break

                    if response.status_code not in [429, 500, 502, 503, 504]:
                        st.error("API Error: " + response.text[:1000])
                        break

                    if attempt < 2:
                        time.sleep(2 ** (attempt + 1))

                except requests.RequestException as error:
                    st.error(str(error))
                    break

            if result:
                answer = result["candidates"][0]["content"]["parts"][0]["text"]
                st.success("AI Response Generated Successfully")
                st.markdown(answer)
                st.caption(
                    f"Model: {model} | Response time: "
                    f"{time.time() - started:.2f} seconds"
                )

st.divider()
st.caption("NEXGATE AI | Portfolio Prototype")
