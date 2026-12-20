import random
import streamlit as st

st.set_page_config(page_title="Maxfiy Kodni Buz", page_icon="🔐")
st.title("🔐 Maxfiy Kodni Buz (Bulls & Cows)")
st.write("Kompyuter raqamlari takrorlanmaydigan **4 xonali** maxfiy kod o'yladi. Mantiq yordamida uni toping!")

with st.expander("📖 O'yin qoidalari"):
    st.write("""
    - **🐂 Buqa:** Raqam to'g'ri va **o'z joyida** turibdi.
    - **🐄 Sigir:** Raqam kodda bor, lekin **joyi noto'g'ri**.
    - *Misol:* Maxfiy kod **4271**, sizning taxminingiz **1234** bo'lsa: **1 ta Buqa** (2 raqami joyida) va **2 ta Sigir** (1 va 4 raqamlari boshqa joyda) chiqadi.
    """)

# O'yinni boshlash / qayta tiklash
def yangi_oyin():
    raqamlar = list("0123456789")
    random.shuffle(raqamlar)
    if raqamlar[0] == "0":
        raqamlar[0], raqamlar[1] = raqamlar[1], raqamlar[0]
    st.session_state.kod = "".join(raqamlar[:4])
    st.session_state.tarix = []
    st.session_state.tugadi = False

if "kod" not in st.session_state:
    yangi_oyin()

# Taxmin kiritish
if not st.session_state.tugadi:
    with st.form("taxmin_formasi", clear_on_submit=True):
        taxmin = st.text_input("4 xonali son kiriting (raqamlar takrorlanmasin):", max_chars=4)
        yuborish = st.form_submit_button("Tekshirish 🔍")

        if yuborish:
            if len(taxmin) != 4 or not taxmin.isdigit():
                st.error("Iltimos, aniq 4 ta raqam kiriting!")
            elif len(set(taxmin)) != 4:
                st.warning("Raqamlar takrorlanmasligi kerak!")
            else:
                buqalar = sum(1 for i in range(4) if taxmin[i] == st.session_state.kod[i])
                sigirlar = sum(1 for r in taxmin if r in st.session_state.kod) - buqalar
                
                st.session_state.tarix.insert(0, {
                    "Urinish": len(st.session_state.tarix) + 1,
                    "Taxmin": taxmin,
                    "Natija": f"🐂 {buqalar} Buqa  |  🐄 {sigirlar} Sigir"
                })

                if buqalar == 4:
                    st.session_state.tugadi = True
                    st.rerun()

if st.session_state.tugadi:
    st.success(f"🎉 Qoyil! Maxfiy kod **{st.session_state.kod}** ni {len(st.session_state.tarix)} ta urinishda buzdingiz!")
    st.balloons()
    if st.button("🔄 Yangi kod o'ylash"):
        yangi_oyin()
        st.rerun()

# Urinishlar jadvali
if st.session_state.tarix:
    st.subheader("📊 Tahlil jadvali:")
    st.table(st.session_state.tarix)
