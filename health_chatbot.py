import streamlit as st

st.set_page_config(page_title="HealthBot")

st.title("🩺 HealthBot - Smart Health Assistant")
st.markdown(
    "**Disclaimer:** This chatbot provides general health information only. "
    "It is not a substitute for professional medical advice."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Describe your health question...")

def healthbot_response(text):
    text = text.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "Hello! 😊 How can I help you with your health today?"

    elif "fever" in text:
        return (
            "Fever can be a sign of infection. "
            "Drink plenty of fluids, take rest, and monitor your temperature. "
            "If fever persists for more than 2 days, consult a doctor."
        )

    elif "headache" in text:
        return (
            "Headaches can occur due to stress, dehydration, or lack of sleep. "
            "Try drinking water, resting, and reducing screen time."
        )

    elif "cold" in text or "cough" in text:
        return (
            "For cold or cough, warm fluids, steam inhalation, and rest may help. "
            "If symptoms worsen, please see a healthcare professional."
        )

    elif "diet" in text or "nutrition" in text:
        return (
            "A balanced diet includes fruits, vegetables, proteins, whole grains, "
            "and adequate water intake."
        )

    elif "exercise" in text:
        return (
            "Regular exercise helps improve physical and mental health. "
            "Aim for at least 30 minutes of physical activity daily."
        )

    elif "thank" in text:
        return "You're welcome! 😊 Take care of your health."

    else:
        return (
            "I’m not sure about that. "
            "Please consult a qualified doctor for accurate medical advice."
        )

# Process input
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = healthbot_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)
