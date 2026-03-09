import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


# session

if "page" not in st.session_state:
    st.session_state.page = "login"

if "token" not in st.session_state:
    st.session_state.token = None



# login function

def login_page():
    st.title("Recruiter Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        response = requests.post(
            f"{API_URL}/login",
            json={"email": email, "password": password}
        )

        if response.status_code == 200:
            data = response.json()
            st.session_state.token = data["access_token"]
            st.session_state.page = "main"
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.markdown("---")
    if st.button("New user? Register here"):
        st.session_state.page = "register"
        st.rerun()



# registeration function

def register_page():
    st.title("Create Recruiter Account")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        response = requests.post(
            f"{API_URL}/register",
            json={"email": email, "password": password}
        )

        if response.status_code == 200:
            st.success("Registration successful! Please login.")
            st.session_state.page = "login"
            st.rerun()
        else:
            st.error("User already exists")

    if st.button("Back to Login"):
        st.session_state.page = "login"
        st.rerun()



# main function

def main_page():
    st.title("Recruiter AI Assistant")

    if st.button("Logout"):
        st.session_state.token = None
        st.session_state.page = "login"
        st.rerun()

    st.header("Upload Resume")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file is not None:
        files = {"file": uploaded_file}
        headers = {"Authorization": f"Bearer {st.session_state.token}"}

        response = requests.post(
            f"{API_URL}/upload_resume",
            files=files,
            headers=headers
        )

        if response.status_code == 200:
            st.success("Resume uploaded successfully!")
        else:
            st.error("Upload failed")

    st.header("Ask Questions")

    question = st.text_input("Ask something about the resume")

    if st.button("Submit Question"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            headers = {
                "Authorization": f"Bearer {st.session_state.token}"
        }

        response = requests.post(
            f"{API_URL}/ask",
            json={"question": question.strip()},
            headers=headers
        )

        if response.status_code == 200:
            answer = response.json()["answer"]
            st.write("### Answer:")
            st.write(answer)
        else:
            st.error(f"{response.status_code}: {response.text}")



# router function

if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "register":
    register_page()

elif st.session_state.page == "main":
    main_page()