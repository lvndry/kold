# Kold Backend 🧊

> **FastAPI-powered backend for AI-driven LinkedIn cold message generation**

The Kold backend is a high-performance FastAPI service that combines web scraping, PDF processing, and AI to extract LinkedIn profile data and generate personalized cold messages.

## 🏗️ Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    ┌─────────────────┐    │   LinkedIn      │
│   (Next.js)     │◄──►│   FastAPI       │◄──►│   Website       │
└─────────────────┘    │   Backend       │    └─────────────────┘
                       └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   Mistral AI    │
                       │   (LLM API)     │
                       └─────────────────┘
```

## ✨ Key Features

- **🔍 LinkedIn Profile Extraction**: Automated profile data extraction using Playwright
- **📄 PDF Processing**: Advanced PDF text extraction and AI-powered parsing
- **🤖 AI Message Generation**: Intelligent cold message creation with Mistral AI
- **🛡️ Anti-Detection**: Sophisticated browser automation to avoid LinkedIn detection
- **⚡ High Performance**: Async/await architecture for optimal performance
- **🔒 Secure**: Environment-based credential management
- **📊 Comprehensive Logging**: Detailed logging with loguru for debugging

## 🚀 Quick Start

### Prerequisites

- Python 3.11+ and uv
- LinkedIn account credentials
- Mistral AI API key
- Git

### Installation

1. **Clone and navigate to backend**
   ```bash
   cd apps/backend
   ```

2. **Create virtual environment and install dependencies**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```

3. **Set up environment variables**

   Create a `.env` file:
   ```env
   LINKEDIN_EMAIL=your-linkedin-email@example.com
   LINKEDIN_PASSWORD=your-linkedin-password
   MISTRAL_API_KEY=your-mistral-api-key
   ```

4. **Run the development server**
   ```bash
   uvicorn main:app --reload --port 8000
   ```

5. **Access the API**

   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/kold/ping

## 📁 Project Structure

```
apps/backend/
├── main.py                          # FastAPI application entry point
├── pyproject.toml                   # Python project configuration
├── Dockerfile                       # Container configuration
├── render.yaml                      # Deployment configuration
├── src/
│   ├── __init__.py
│   ├── cold_message_generator.py    # AI message generation logic
│   ├── linkedin_profile_extractor.py # LinkedIn scraping & PDF processing
│   ├── exceptions.py                # Custom exception classes
│   └── routes/
│       ├── __init__.py
│       ├── auth.py                  # Authentication endpoints
│       ├── message.py               # Message generation endpoints
│       └── ping.py                  # Health check endpoints
├── downloads/                       # PDF storage directory
├── logs/                           # Application logs
└── legacy/                         # Legacy code
```

## 🔧 Core Components

### 1. FastAPI Application (`main.py`)

The main application entry point that initializes the FastAPI app with CORS middleware and includes all route modules.

```python
app = FastAPI(title="Kold", root_path="/kold")
app.add_middleware(CORSMiddleware, allow_origins=["*"])
app.include_router(auth.router)
app.include_router(message.router)
app.include_router(ping.router)
```

### 2. LinkedIn Profile Extractor (`linkedin_profile_extractor.py`)

The core component responsible for:
- **Browser Automation**: Using Playwright for LinkedIn interaction
- **PDF Download**: Extracting profile data as PDF
- **Data Extraction**: Using AI to parse PDF content
- **Profile Analysis**: Structuring extracted data

#### Key Classes:

- **`LinkedInBrowser`**: Manages browser automation with anti-detection measures
- **`PDFExtractor`**: Extracts text from PDFs and uses AI for structured parsing
- **`LinkedInExtractor`**: Orchestrates the complete extraction workflow

### 3. Cold Message Generator (`cold_message_generator.py`)

Generates personalized cold messages using:
- **Profile Analysis**: Processes extracted LinkedIn data
- **Prompt Engineering**: Creates context-specific prompts
- **AI Generation**: Uses Mistral AI for message creation
- **Message Types**: Supports different use cases

#### Supported Message Types:
- **Cold Introduction**: General networking messages
- **Hiring**: Messages for recruiting candidates
- **Job Seeking**: Messages for job applications

### 4. API Routes (`routes/`)

- **Message Routes** (`routes/message.py`): `POST /kold/message` - Generate cold messages
- **Authentication Routes** (`routes/auth.py`): `POST /kold/auth/authenticate` - User authentication
- **Health Check Routes** (`routes/ping.py`): `GET /kold/ping` - Service health monitoring

## 🔄 Data Flow

### Message Generation Flow

```
1. Frontend Request
   └── POST /kold/message
       ├── profile_url: LinkedIn profile URL
       ├── type: Message type (hiring/job_seeking/cold_introduction)
       ├── job_title: Target job title (optional)
       └── company_name: Target company (optional)

2. Backend Processing
   ├── Validate request payload
   ├── Extract LinkedIn profile data
   │   ├── Login to LinkedIn
   │   ├── Navigate to profile
   │   ├── Download PDF
   │   └── Extract structured data
   ├── Generate AI prompt based on message type
   ├── Call Mistral AI API
   └── Return generated message

3. Response
   └── { "cold_message": "Generated message text" }
```

## 🛡️ Security & Anti-Detection

### Browser Anti-Detection

The system implements several measures to avoid LinkedIn detection:

1. **Random User Agents**: Rotates between common browser user agents
2. **Viewport Randomization**: Uses different screen resolutions
3. **Timezone Variation**: Randomizes browser timezone settings
4. **Stealth Scripts**: Removes automation indicators
5. **Request Delays**: Implements random delays between actions
6. **Header Customization**: Uses realistic HTTP headers

### Credential Security

- Credentials stored in environment variables
- No hardcoded secrets in code
- Secure credential passing between components
- Session management for authentication

## 📊 Data Models

### ProfileData

```python
class ProfileData(BaseModel):
    name: str
    location: str
    about: str
    company: str
    experience: list[dict]
    education: list[dict]
    skills: list[str]
    languages: list[str]
    projects: list[dict]
    contact_info: dict
```

### Message Payloads

```python
class HiringPayload(BaseModel):
    position_title: str
    company_name: str

class JobSeekingPayload(BaseModel):
    position_title: str
    company_name: str | None

class ColdIntroductionPayload(BaseModel):
    pass
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `LINKEDIN_EMAIL` | LinkedIn account email | Yes |
| `LINKEDIN_PASSWORD` | LinkedIn account password | Yes |
| `MISTRAL_API_KEY` | Mistral AI API key | Yes |

### LinkedIn Extractor Configuration

```python
class LinkedInExtractorConfig(BaseModel):
    download_path: str = "./downloads"
    headless: bool = False
    timeout: int = 50000
    wait_after_login: int = 1000
```

## 🛠️ Development

### Code Quality Tools

```bash
# Format code
uv run black src/
uv run isort src/

# Lint code
uv run ruff check src/
uv run ruff format src/

# Type check
uv run mypy src/
```

### Testing

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src

# Run specific test file
uv run pytest tests/test_linkedin_extractor.py

# Run tests with verbose output
uv run pytest -v
```

### Development Server

```bash
# Run with auto-reload
uv run uvicorn main:app --reload --port 8000

# Run in production mode
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🚀 Deployment

### Docker Deployment

```bash
# Build Docker image
docker build -t kold-backend .

# Run container
docker run -p 8000:8000 kold-backend
```

### Render Deployment

The `render.yaml` file configures:
- Service type and runtime
- Environment variables
- Health checks
- Auto-scaling rules

## 📈 Monitoring & Logging

### Logging Strategy

- **Structured Logging**: Using loguru for consistent formatting
- **Log Rotation**: Daily rotation with 7-day retention
- **Error Tracking**: Comprehensive error logging
- **Performance Monitoring**: Request timing and success rates

### Health Checks

- **Service Health**: `/kold/ping` endpoint
- **Dependency Health**: LinkedIn and Mistral AI connectivity
- **Resource Monitoring**: Memory and CPU usage

## 🐛 Troubleshooting

### Common Issues

1. **LinkedIn Login Failures**
   - Check credentials validity
   - Verify 2FA settings
   - Check for account restrictions

2. **PDF Download Issues**
   - Verify profile accessibility
   - Check network connectivity
   - Review browser automation logs

3. **AI Generation Failures**
   - Validate Mistral API key
   - Check API rate limits
   - Review prompt formatting

### Debug Mode

Enable debug logging by setting:
```python
logger.add("logs/debug.log", level="DEBUG")
```

## 📚 API Documentation

### Endpoints

- `POST /kold/message` - Generate cold message
- `GET /kold/ping` - Health check
- `POST /kold/auth/authenticate` - Authentication

### Interactive Documentation

Access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🙏 Acknowledgments

We'd like to thank the following amazing libraries and tools that make this project possible:

### Core Dependencies

- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern, fast web framework for building APIs with Python
- **[Playwright](https://playwright.dev/)** - Reliable browser automation for web scraping
- **[Mistral AI](https://mistral.ai/)** - Powerful AI models for intelligent message generation
- **[Pydantic](https://pydantic.dev/)** - Data validation using Python type annotations
- **[Loguru](https://loguru.readthedocs.io/)** - Python logging made simple and powerful

### Development Tools

- **[uv](https://github.com/astral-sh/uv)** - Fast Python package installer and resolver
- **[Ruff](https://ruff.rs/)** - Extremely fast Python linter and formatter
- **[MyPy](https://mypy.readthedocs.io/)** - Static type checker for Python
- **[Black](https://black.readthedocs.io/)** - Uncompromising Python code formatter
- **[isort](https://pycqa.github.io/isort/)** - Python import sorting utility
- **[pytest](https://pytest.org/)** - Framework for writing and running tests

### Utility Libraries

- **[pdfplumber](https://github.com/jsvine/pdfplumber)** - Plumb a PDF for detailed information about each char, rect, line, et cetera
- **[httpx](https://www.python-httpx.org/)** - A fully featured HTTP client for Python
- **[python-dotenv](https://github.com/theskumar/python-dotenv)** - Read key-value pairs from a .env file and set them as environment variables
- **[litellm](https://github.com/BerriAI/litellm)** - Library to simplify LLM API calls

### Deployment & Infrastructure

- **[Uvicorn](https://www.uvicorn.org/)** - Lightning-fast ASGI server implementation
- **[Docker](https://www.docker.com/)** - Containerization platform
- **[Render](https://render.com/)** - Cloud platform for hosting web services

---

*This backend powers the Kold application, providing the intelligence and automation needed to generate personalized LinkedIn cold messages. The combination of web scraping, AI processing, and robust error handling makes it a powerful tool for professional networking.*

For more detailed information, see the documentation in the `docs/` folder.
