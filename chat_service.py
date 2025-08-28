import dashboard
import streamlit as st
import data_to_text_loader
import warnings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import ConversationalRetrievalChain
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Suppress LangChain deprecation warnings for stable functionality
warnings.filterwarnings("ignore", category=DeprecationWarning, module="langchain*")

def do_chat(source_data):
  """
  This function is to build conversation chain by using text chunks and vector srore.
  Args:
    source_data: dictionary containing data of source, source_type and api_key

  Returns:
    None
  """

  text = covert_data_into_text(source_data["source"], source_data["source_type"])
  text_chunks = get_text_chunks(text)
  knowledge_base = get_vectorstore(text_chunks)
  st.session_state.conversation = get_conversation_chain(knowledge_base, source_data["api_key"])
  st.session_state.process_complete = True

def render_user_question():
  """
  This function is to render user question input box.
  Args:
    None

  Returns:
    None
  """

  dashboard.render_user_question()

def covert_data_into_text(source, source_type):
  """
  This function is to covert given data into text form.
  Args:
    source: Given data_source
    source_type: Given Source Data_Type

  Returns:
    string: Text data
  """

  return data_to_text_loader.call(source, source_type)

def get_text_chunks(text):
  """
  This function is to make chunks of given data.
  Args:
    text: text data in string format

  Returns:
    list: chunks of given data
  """

  if text:
    rcts = RecursiveCharacterTextSplitter(
      chunk_size = 250,
      chunk_overlap = 25,
      separators = ["\n\n", "\n", r"(?<=\.)", " ", ""]
    )
    return rcts.split_text(text)

def get_vectorstore(text_chunks):
  """
  This function is to convert text chunks into vector embeddings and store in a DB.
  Args:
    text_chunks: list of text chunks

  Returns:
    FAISS: vector datatore 
  """

  embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
  return FAISS.from_texts(text_chunks, embeddings)

def get_conversation_chain(knowledge_base, openai_api_key):
  """
  This function is to iniate conversation chain using llm abd memory buffer.
  Args:
    knowledge_base: FAISS, vector datastore
    openai_api_key: OpenAI API Key

  Returns:
    langchain.chains.conversational_retrieval: conversation chain
  """

  if knowledge_base and openai_api_key:
    llm = ChatOpenAI(
      api_key = openai_api_key,
      model = 'gpt-4o',
      max_tokens = 500,
      temperature = 0)
    
    # Use the modern approach without deprecated ConversationBufferMemory
    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm = llm,
        retriever = knowledge_base.as_retriever(),
        return_source_documents=True
    )
    return conversation_chain
