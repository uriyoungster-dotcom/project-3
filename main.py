import streamlit as st

st.set_page_config(page_title="חיזוי איכות יין", page_icon="🍷")

# יישור הטקסט לימין
st.markdown("""<style>
.stApp { direction: rtl; text-align: right; }
input { direction: ltr; text-align: left; }
</style>""", unsafe_allow_html=True)

# המשקולות שיצאו באימון המודל במחברת
w_alcohol = 0.3090781452926269
w_volatile = -1.2650584518192973
w_sulphates = 0.6955161056654167
w_citric = -0.07912506173733946
b = 2.64591786702998

st.title("🍷 חיזוי איכות יין אדום")
st.write("המודל חוזה את ציון האיכות של יין אדום (בסולם 0–10) לפי 4 מדידות כימיות.")

alcohol = st.number_input("אחוז אלכוהול (% נפח)", min_value=0.0, max_value=20.0, value=9.0, step=0.1)
volatile = st.number_input("חומציות נדיפה (גרם לליטר)", min_value=0.0, max_value=2.0, value=0.3, step=0.01)
sulphates = st.number_input("סולפטים (גרם לליטר)", min_value=0.0, max_value=2.5, value=0.8, step=0.01)
citric = st.number_input("חומצת לימון (גרם לליטר)", min_value=0.0, max_value=1.5, value=0.1, step=0.01)

prediction = w_alcohol * alcohol + w_volatile * volatile + w_sulphates * sulphates + w_citric * citric + b

st.subheader(f"ציון איכות חזוי: {prediction:.2f} מתוך 10")
