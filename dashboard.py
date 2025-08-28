import streamlit as st
from streamlit_chat import message
from langchain_community.callbacks.manager import get_openai_callback

def render():
  """
  This function is to render dashboard page.
  Args:
    None
  
  Returns:
    dictionary: containing data of source, source_type and api_key
  """

  render_header()
  return redner_sidebar()

def render_header():
  """
  This function is to render dashboard header.
  Args:
    None
  
  Returns:
    None
  """

  st.set_page_config(page_title="Do Qucik Q/A on your own data.")
  st.header("MyGPT")

def redner_sidebar():
  """
  This function is to render the sidebar
  Args:
    None

  Returns:
    dictionary: containing data of source, source_type and api_key
  """

  url = None
  source = None
  process = None
  source_type = None
  uploaded_files = None
  openai_api_key = None

  with st.sidebar:
    option = st.selectbox(
        "Select your source data type.",
        ("None", "File (PDF, DOCX, TXT, CSV) English", "Youtube Video English", "Website Blog English"))

    if option == "File (PDF, DOCX, TXT, CSV) English":
      uploaded_files = st.file_uploader("Upload your file",type=['pdf', 'docx', 'txt', 'csv', 'xls'], accept_multiple_files=False)
    elif option in ["Youtube Video English", "Website Blog English"]:
      url = st.text_input("URL")

    if uploaded_files or url:
      openai_api_key = st.text_input("OpenAI API Key", type="password")

    if openai_api_key:
      process = st.button("Process")

    if url:
      source = url
      source_type = "URL"
    elif uploaded_files:
      source = uploaded_files
      source_type = "File"

  return {
    "source": source,
    "process": process,
    "api_key": openai_api_key,
    "source_type": source_type,
  }

def render_user_question():
  """
  This function is to render the sidebar
  Args:
    None

  Returns:
    None
  """

  if st.session_state.process_complete:
    user_question = st.chat_input("Ask Question about your data.")
    if user_question:
      handel_user_input(user_question)

def handel_user_input(user_question):
  """
  This function is to render the sidebar
  Args:
    string: user question string

  Returns:
    None
  """

  # Initialize chat history if it doesn't exist
  if st.session_state.chat_history is None:
    st.session_state.chat_history = []

  with get_openai_callback() as cb:
    # Create the chat history in the format expected by ConversationalRetrievalChain
    chat_history_pairs = []
    for i in range(0, len(st.session_state.chat_history), 2):
      if i + 1 < len(st.session_state.chat_history):
        human_msg = st.session_state.chat_history[i].content.replace(prompt_template(), "")
        ai_msg = st.session_state.chat_history[i + 1].content
        chat_history_pairs.append((human_msg, ai_msg))
    
    response = st.session_state.conversation.invoke({
        'question': (prompt_template() + user_question),
        'chat_history': chat_history_pairs
    })
    
    # Simulate message objects for display
    from types import SimpleNamespace
    user_msg = SimpleNamespace(content=prompt_template() + user_question)
    ai_msg = SimpleNamespace(content=response['answer'])
    
    st.session_state.chat_history.extend([user_msg, ai_msg])

  response_container = st.container()

  with response_container:
    for i, messages in enumerate(st.session_state.chat_history):
      if i % 2 == 0:
        message(messages.content.replace(prompt_template(), ""), is_user=True, key=str(i))
      else:
        message(messages.content, key=str(i))

def prompt_template():
  return """
  Imagine yourself as a General Model who can answer questions from the given data,
  (the user will provide to you). Don't give any info outside the provided data. Act politely and professionally. Also
  if you cannot find the answer in given data, Excuse the user humbly
  like Sorry I am not to see any info from the provided data.
  Now give the answer of the following question.

  """
