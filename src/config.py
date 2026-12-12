
import os

import streamlit as st
from dotenv import load_dotenv


# Load local .env values (used during development)
load_dotenv()


def get_gemini_api_key():

    # First check environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    # Then check Streamlit Cloud Secrets
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
        if api_key:
            return api_key
    except Exception:
        pass

    raise ValueError(
        "GEMINI_API_KEY is missing. "
        "Configure it in your local .env file "
        "or Streamlit Cloud Secrets."
    )
