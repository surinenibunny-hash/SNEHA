import streamlit as st
import requests
import json

# ------------------------------
# CONFIGURATION
# ------------------------------
HF_API_URL = "https://api-inference.huggingface.co/models/ibm-granite/granite-3.2-2b-instruct"
HF_TOKEN = "YOUR_HUGGINGFACE_API_TOKEN"  # Replace with your Hugging Face token

headers = {"Authorization": f"Bearer {HF_TOKEN}"}

# ------------------------------
# HELPER FUNCTION
# ------------------------------
def query_ibm_model(prompt):
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 300,
            "temperature": 0.7,
            "return_full_text": False
        }
    }
    response = requests.post(HF_API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        data = response.json()
        if isinstance(data, list) and "generated_text" in data[0]:
            return data[0]["generated_text"]
        else:
            return "⚠️ Unexpected response format from model."
    else:
        return f"❌ Error {response.status_code}: {response.text}"

# ------------------------------
# STREAMLIT UI
# ------------------------------
st.set_page_config(page_title="Personal Finance Chatbot", page_icon="💰", layout="centered")

st.title("💬 Personal Finance Chatbot")
st.caption("Powered by IBM Granite 3.2 2B and Streamlit")

# User profile selection
st.sidebar.header("User Profile")
user_type = st.sidebar.radio("Select your category:", ["Student", "Professional"])

st.sidebar.write("💡 This helps personalize financial advice for your context.")

# Chat input
st.markdown("### Ask me anything about your finances:")
user_input = st.text_area("💭 Example: 'How can I start saving money as a student?'")

if st.button("Ask AI"):
    if not user_input.strip():
        st.warning("Please enter a question or message.")
    else:
        with st.spinner("Thinking..."):
            # Contextual prompt
            prompt = f"""
You are an AI-powered personal finance assistant developed using IBM Granite 3.2 2B model.
Your job is to help users with financial planning, saving, investment, and budgeting.
Adjust tone and detail according to user type.

User Type: {user_type}
User Question: {user_input}

Provide a clear, friendly, and practical answer.
"""
            output = query_ibm_model(prompt)
            st.success("Here's your answer:")
            st.write(output)

# ------------------------------
# Footer
# ------------------------------
st.markdown("---")
st.markdown("✅ *Personal Finance Chatbot | Built with IBM Generative AI + Streamlit*")
