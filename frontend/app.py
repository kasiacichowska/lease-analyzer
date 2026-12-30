import requests
import streamlit as st

ADDRESS = "http://127.0.0.1:8000"

st.title("Analizator umów")
pdf = st.file_uploader("Prześlij pdf ze swoją umową najmu", type="pdf")
if st.button("Analizuj"):
    if pdf is None:
        st.error("Brak pliku.")
    else:
        with st.spinner("Analizuję umowę"):
            response = requests.post(
                f"{ADDRESS}/analyze",
                files={"file": (pdf.name, pdf.getvalue(), "application/pdf")},
                timeout=300,
            )
        if response.status_code == 200:
            dane = response.json()
            st.markdown(dane["summary"])
            for report in dane["reports"]:
                with st.expander(report["agent"]):
                    for finding in report["findings"]:
                        st.markdown(
                            f"{finding['topic']}, {finding['assessment']}, {finding['explanation']}"
                        )
        else:
            st.error(response.json()["detail"])
