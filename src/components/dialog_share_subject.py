import streamlit as st

import segno
import io

@st.dialog("share class link")
def share_subject_dialog(subject_name, subject_code):
<<<<<<< HEAD
    app_domain = "superclassnova.streamlit.app"
=======
    app_domain = "classnova-main.streamlit.app"
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header("Scan to join")

    qr = segno.make(join_url)

    out = io.BytesIO()

    qr.save(out, kind='png', scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('### Copy link')
        st.code(join_url, language="text")
        st.code(subject_code, language="text")
        st.info('Copy this link to share on Whatsapp or Email')

    with col2:
        st.markdown('### Scan to join')
        st.image(out.getvalue(), caption='QRCODE for class joining')