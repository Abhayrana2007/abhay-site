import streamlit as st

# Website ka title - Yahan aapka naam dikhega
st.title(f"👋 Namaste, Main hoon Abhay!")

# Ek chota sa description aapke baare mein
st.write("""
Welcome to my corner of the internet! Main ek budding Python developer hoon
aur coding ki duniya mein naye experiments kar raha hoon.
""")

# Aapki skills ya interests
st.header("💡 Meri Kuch Skills aur Interests")
st.markdown("- Python Programming (Abhi seekh raha hoon!)")
st.markdown("- Web Development with Streamlit")
st.markdown("- Automation ke ideas explore kar raha hoon")
st.markdown("- Naye gaane sunna aur explore karna 🎶")

# Ek button jo kuch interactive kare
st.header("✨ Kuch Mazedaar Karein?")
if st.button('Click for a Random Python Fact!'):
    # Yahan hum ek random Python fact dikhayenge
    import random
    facts = [
        "Python ka naam 'Monty Python's Flying Circus' comedy show se aaya hai.",
        "Python 1991 mein release hui thi.",
        "Google ne apni pehli search engine Python mein likhi thi.",
        "Python Data Science aur AI mein sabse zyada use hoti hai.",
        "Ek 'Zen of Python' hai jo iske principles batata hai.",
    ]
    st.info(random.choice(facts)) # Ek random fact dikhayenge

# User se feedback lene ke liye
st.header("💬 Mujhse Contact Karein")
user_message = st.text_area("Koi message ya suggestion dena chahte hain, Abhay?")
if st.button('Send Message'):
    if user_message:
        st.success("Aapka message mil gaya Abhay! Dhanyavaad.")
        # Yahan aap is message ko future mein save karne ka code likh sakte hain
        print(f"Abhay ko message mila: {user_message}") # Abhi ke liye terminal mein print hoga
    else:
        st.warning("Kuch likhna toh padega Abhay!")

st.write("---")
st.caption("Made with Python & Streamlit | 2026")