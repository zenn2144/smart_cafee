import streamlit as st

def load_css():

    st.markdown("""
<style>

/* BACKGROUND */
.stApp{
background:linear-gradient(-45deg,#2b1d0e,#4e342e,#6d4c41,#3e2723);
background-size:400% 400%;
animation:gradient 15s ease infinite;
color:white;
}

@keyframes gradient{
0%{background-position:0% 50%;}
50%{background-position:100% 50%;}
100%{background-position:0% 50%;}
}

/* HERO */
.hero{
text-align:center;
padding:90px;
}

.hero h1{
font-size:60px;
color:#FFD54F;
}

/* CARD */
.card{
background:rgba(255,255,255,0.08);
padding:20px;
border-radius:20px;
backdrop-filter:blur(12px);
box-shadow:0 10px 30px rgba(0,0,0,0.4);
transition:0.3s;
}

.card:hover{
transform:scale(1.05);
box-shadow:0 15px 40px rgba(0,0,0,0.6);
}

/* BUTTON */
.stButton>button{
background:#FFC107;
color:black;
font-weight:bold;
border-radius:12px;
padding:10px 20px;
}

.stButton>button:hover{
transform:scale(1.05);
background:#FFD54F;
}

</style>
""", unsafe_allow_html=True)