import os
from uuid import uuid4
import streamlit as st
from PyPDF2 import PdfReader
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_community.document_loaders.word_document import Docx2txtLoader
from langchain_community.document_loaders.youtube import YoutubeLoader

def call(source, source_type):
  """
  This function is to get text from given data.
  Args:
    source: Given data_source
    source_type: Given Source Data_Type

  Returns:
    string: Data Text
  """

  return get_text_from_data(source, source_type)

def get_text_from_data(source, source_type):
  """
  This function is to get text from given data.
  Args:
    source: Given data_source
    source_type: Given Source Data_Type

  Returns:
    string: Data Text
  """

  if source_type == "File":
    return get_text_from_file(source)
  elif source_type == "URL":
    if "youtube" in source:
      return get_text_from_youtube_video(source)
    else:
      return get_text_from_website_page(source)
  else:
    print("No data has been provided.")

def get_text_from_youtube_video(url):
    # Extract video ID from the URL
    import re
    
    print(f"DEBUG: Processing URL: {url}")
    
    # Extract video ID using regex to handle both youtube.com and youtu.be formats
    video_id = None
    
    # Handle youtube.com format
    if "youtube.com" in url:
        print("DEBUG: Detected youtube.com format")
        match = re.search(r'v=([a-zA-Z0-9_-]+)', url)
        if match:
            video_id = match.group(1)
            print("video id in youtube.com is ",video_id)
    
    # Handle youtu.be format
    elif "youtu.be" in url:
        print("DEBUG: Detected youtu.be format")
        match = re.search(r'youtu\.be/([a-zA-Z0-9_-]+)', url)
        if match:
            video_id = match.group(1)
            print("video id in youtu.be is ",video_id)
        else:
            print("DEBUG: No match found for youtu.be pattern")

    
    if not video_id:
        print("DEBUG: Could not extract video ID")
        raise ValueError("Could not extract video ID from URL")
    
    print(f"DEBUG: Final video_id = {video_id}")
    
    try:
        # Get transcript directly using YouTube Transcript API
        # Create an instance of YouTubeTranscriptApi and call fetch
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)
        
        # Combine all transcript parts into a single text
        # transcript is a FetchedTranscript containing FetchedTranscriptSnippet objects
        text = " ".join([snippet.text for snippet in transcript])
        print(text)  # Print the extracted text
        return text
        
    except Exception as e:
        # Fallback to LangChain loader if direct API fails
        try:
            loader = YoutubeLoader.from_youtube_url(f"https://www.youtube.com/watch?v={video_id}")
            return populate_text_from_loader(loader)
        except Exception as fallback_error:
            raise Exception(f"Failed to extract transcript: {str(e)}. Fallback also failed: {str(fallback_error)}")

def get_text_from_website_page(url):
  """
  This function is to get text from website page.
  Args:
    url: url of website

  Returns:
    string: Data Text
  """

  loader = WebBaseLoader(url)
  return populate_text_from_loader(loader)

def get_text_from_file(file):
  """
  This function is to get text from file (pdf, docx, txt, csv).
  Args:
    file: local file data

  Returns:
    string: Data Text
  """

  text = ""
  file_name_details = os.path.splitext(file.name)
  file_extension = file_name_details[1]
  filepath = save_file_temporarily(file, file_extension)

  if file_extension == ".pdf":
    text = get_pdf_text(file)
  elif file_extension == ".docx":
    text = get_docx_text(filepath)
  elif file_extension == ".csv":
    text = get_csv_text(filepath)
  elif file_extension == ".txt":
    text = get_txt_text(filepath)
  else:
    st.stop()

  os.remove(filepath)
  return text

def save_file_temporarily(file, file_extension):
  content = file.read()
  filename = f"{uuid4()}{file_extension}"
  filepath = os.path.join("uploads", filename)
  with open(filepath, "wb") as buffer:
    buffer.write(content)

  return filepath

def get_pdf_text(file):
  """
  This function is to get text from PDF file.
  Args:
    file: pdf file

  Returns:
    string: Data Text
  """

  text = ""
  pdf_reader = PdfReader(file)
  for page in pdf_reader.pages:
      text += page.extract_text()
  return text

def get_txt_text(file):
  """
  This function is to get text from TXT file.
  Args:
    file: doc file

  Returns:
    string: Data Text
  """

  with open(file, 'r') as f:
    content = f.read()
    return content

def get_docx_text(file):
  """
  This function is to get text from Doc file.
  Args:
    file: doc file

  Returns:
    string: Data Text
  """

  loader = Docx2txtLoader(file)
  return populate_text_from_loader(loader)

def get_csv_text(file):
  """
  This function is to get text from CSV file.
  Args:
    source: csv file

  Returns:
    string: Data Text
  """

  loader = CSVLoader(file)
  return populate_text_from_loader(loader)

def populate_text_from_loader(loader):
  text = ""
  pages = loader.load()

  for page in pages:
    text += page.page_content
    
    print(text)

  return text
