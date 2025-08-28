import dashboard
import chat_service
import streamlit as st
import os
from dotenv import load_dotenv

def run():
  """
  This function is to run app by rendering dashboard and initaing conversation.
  Args:
    None

  Returns:
    None
  """

  config()
  source_data = render_dashboard()
  if source_data["process"]:
    do_chat(source_data)
  render_user_question()

def config():
  """
  This function is to do configuration and initilazing core sessions states.
  Args:
    None

  Returns:
    None
  """

  load_dotenv()
  
  # Set environment variables for better performance and cleaner output
  os.environ.setdefault('USER_AGENT', 'MyGPT-v2.0')
  os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
  
  if "conversation" not in st.session_state:
    st.session_state.conversation = None
  if "chat_history" not in st.session_state:
    st.session_state.chat_history = None
  if "process_complete" not in st.session_state:
    st.session_state.process_complete = None

def render_dashboard():
  """
  This function is to render dashboard.
  Args:
    None

  Returns:
    None
  """

  return dashboard.render()

def do_chat(source_data):
  """
  This function is to handle core logic of chat model.
  Args:
    None

  Returns:
    None
  """

  chat_service.do_chat(source_data)

def render_user_question():
  """
  This function is to render user question box.
  Args:
    None

  Returns:
    None
  """

  dashboard.render_user_question()
