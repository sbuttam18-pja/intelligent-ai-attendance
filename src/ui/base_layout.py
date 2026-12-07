import streamlit as st

<<<<<<< HEAD


=======
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
def style_background_home():

    st.markdown("""
        <style>
<<<<<<< HEAD

=======
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
<<<<<<< HEAD
                    padding:2.5rem !important;
=======
                    padding:3.5rem !important;
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
<<<<<<< HEAD

    st.markdown("""
        <style>

            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top: 1.5rem !important;
            }

            /* FIX WHITE TEXT */
            .stApp,
            .stApp p,
            .stApp label,
            .stApp h1,
            .stApp h2,
            .stApp h3,
            .stApp h4,
            .stApp h5,
            .stApp h6,
            .stApp [data-testid="stMarkdownContainer"],
            .stApp [data-testid="stMarkdownContainer"] * {
                color: #000000 !important;
=======
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
            
            .block-container {
                padding-top:1.5rem !important;    
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
<<<<<<< HEAD
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
            }
=======
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
<<<<<<< HEAD
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;
            }

            h3, h4, p {
                font-family: 'Outfit', sans-serif;
            }

            button {
=======
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
<<<<<<< HEAD
            }

            button[kind="secondary"] {
=======
                }

            button[kind="secondary"]{
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
<<<<<<< HEAD
            }

            button[kind="tertiary"] {
=======
                }

            button[kind="tertiary"]{
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
<<<<<<< HEAD
            }

            button:hover {
                transform: scale(1.05);
            }

        </style>
    """, unsafe_allow_html=True)
=======
                }

            button:hover{
                transform :scale(1.06)}
        </style>  

                """
            ,unsafe_allow_html=True)
>>>>>>> 1c5adfb087ecbb09e368371ae1e7271e631ad088
