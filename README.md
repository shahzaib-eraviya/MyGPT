# MyGPT - AI-Powered Document Q&A Application

A Streamlit-based application that allows users to upload documents, extract YouTube video transcripts, or process website content, then chat with an AI about the content using OpenAI's GPT models.

## Features

- 📄 **Document Processing**: PDF, DOCX, TXT, CSV files
- 🎥 **YouTube Integration**: Extract and process video transcripts
- 🌐 **Website Content**: Process web page content
- 💬 **AI Chat**: Interactive Q&A using OpenAI GPT models
- 🔍 **Vector Search**: FAISS-powered semantic search
- 🐳 **Docker Ready**: Containerized for easy deployment

## Quick Start with Docker

### Prerequisites

- Docker and Docker Compose installed
- OpenAI API key

### 1. Clone and Setup

```bash
git clone <your-repo-url>
cd MyGPT

# Create environment file
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 2. Run with Docker Compose

```bash
docker-compose up -d
```

The application will be available at `http://localhost:8501`

### 3. Stop the Application

```bash
docker-compose down
```

## Manual Docker Build

### Build the Image

```bash
docker build -t mygpt .
```

### Run the Container

```bash
docker run -d \
  --name mygpt-app \
  -p 8501:8501 \
  -e OPENAI_API_KEY=your_api_key_here \
  -v $(pwd)/uploads:/app/uploads \
  mygpt
```

## Local Development

### Prerequisites

- Python 3.11+
- pip

### Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Create uploads directory
mkdir -p uploads

# Set environment variables
export OPENAI_API_KEY=your_api_key_here

# Run the application
streamlit run main.py
```

## Production Deployment

### Environment Variables

- `OPENAI_API_KEY` - Required: Your OpenAI API key
- `USER_AGENT` - Optional: Custom user agent string
- `HF_HOME` - Optional: HuggingFace cache directory
- `TRANSFORMERS_CACHE` - Optional: Transformers cache directory

### Cloud Deployment Options

#### 1. Railway

```bash
railway login
railway new
railway add
railway deploy
```

#### 2. Render

1. Connect your GitHub repository
2. Set environment variables in Render dashboard
3. Deploy using the Dockerfile

#### 3. Google Cloud Run

```bash
# Build and push to Google Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/mygpt

# Deploy to Cloud Run
gcloud run deploy --image gcr.io/PROJECT_ID/mygpt --platform managed
```

#### 4. AWS ECS/Fargate

Use the Dockerfile with AWS ECS for production deployment.

## Usage

1. **Upload a Document**: PDF, DOCX, TXT, or CSV file
2. **Enter a YouTube URL**: Both youtube.com and youtu.be formats supported
3. **Enter a Website URL**: Extract content from web pages
4. **Start Chatting**: Ask questions about the processed content

## Supported File Types

- **PDF** - Extracted using PyPDF2
- **DOCX** - Microsoft Word documents
- **TXT** - Plain text files
- **CSV** - Comma-separated values

## Architecture

- **Frontend**: Streamlit web interface
- **Backend**: Python with LangChain
- **AI Model**: OpenAI GPT-4
- **Vector Store**: FAISS with HuggingFace embeddings
- **Document Processing**: Various loaders for different file types

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**

   - Ensure your API key is correctly set in environment variables
   - Check your OpenAI account has sufficient credits
2. **YouTube Video Not Found**

   - Verify the video has available transcripts
   - Check if the video is publicly accessible
3. **Memory Issues**

   - Large documents may require more RAM
   - Consider splitting large files
4. **HuggingFace Model Download Issues**

   - Ensure internet connectivity for initial model download
   - Models are cached after first download

### Logs

Check application logs:

```bash
# Docker Compose
docker-compose logs mygpt

# Docker
docker logs mygpt-app
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with Docker
5. Submit a pull request

## License

MIT License - see LICENSE file for details
