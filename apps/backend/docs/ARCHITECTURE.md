# Backend Architecture Documentation

## Overview

The Kold backend is a FastAPI-based service that provides AI-powered LinkedIn cold message generation. It combines web scraping, PDF processing, and AI to extract LinkedIn profile data and generate personalized messages.

## 🏗️ System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   FastAPI       │    │   LinkedIn      │
│   (Next.js)     │◄──►│   Backend       │◄──►│   Website       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   Mistral AI    │
                       │   (LLM API)     │
                       └─────────────────┘
```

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

The main application entry point that:
- Initializes the FastAPI app with CORS middleware
- Includes all route modules
- Configures the root path as `/kold`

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

##### `LinkedInBrowser`
- Manages browser automation with Playwright
- Handles LinkedIn login and navigation
- Downloads profile PDFs
- Implements anti-detection measures

```python
class LinkedInBrowser:
    async def login(self) -> bool
    async def navigate_to_profile(self, profile_url: str) -> None
    async def download_pdf(self, filename: str) -> str
```

##### `PDFExtractor`
- Extracts text from PDF files using `pdfplumber`
- Uses Mistral AI to parse and structure profile data
- Returns structured `ProfileData` objects

```python
class PDFExtractor:
    async def extract_text_from_pdf(self, pdf_path: str) -> str
    async def extract_profile_data(self, pdf_path: str) -> ProfileData
```

##### `LinkedInExtractor`
- Orchestrates the complete extraction workflow
- Manages browser lifecycle
- Handles batch processing
- Provides convenience functions

### 3. Cold Message Generator (`cold_message_generator.py`)

Generates personalized cold messages using:
- **Profile Analysis**: Processes extracted LinkedIn data
- **Prompt Engineering**: Creates context-specific prompts
- **AI Generation**: Uses Mistral AI for message creation
- **Message Types**: Supports different use cases

#### Message Types:

1. **Cold Introduction**: General networking messages
2. **Hiring**: Messages for recruiting candidates
3. **Job Seeking**: Messages for job applications

#### Key Functions:

```python
async def generate_cold_message(
    linkedin_url: str,
    credential_email: str,
    credential_password: str,
    payload: HiringPayload | JobSeekingPayload | ColdIntroductionPayload,
) -> str
```

### 4. API Routes (`routes/`)

#### Message Routes (`routes/message.py`)
- `POST /kold/message` - Generate cold messages
- Validates request payload
- Orchestrates the generation process
- Returns formatted messages

#### Authentication Routes (`routes/auth.py`)
- `POST /kold/auth/authenticate` - User authentication
- Handles session management
- Validates user credentials

#### Health Check Routes (`routes/ping.py`)
- `GET /kold/ping` - Service health monitoring
- Returns service status and uptime

## 🔄 Data Flow

### 1. Message Generation Flow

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

### 2. Profile Extraction Flow

```
1. LinkedIn Login
   ├── Browser initialization with anti-detection
   ├── Navigate to LinkedIn login page
   ├── Fill credentials and submit
   └── Verify successful login

2. Profile Navigation
   ├── Navigate to target profile URL
   ├── Wait for page load
   └── Verify profile accessibility

3. PDF Download
   ├── Click "More actions" button
   ├── Click "Save to PDF" option
   ├── Wait for download completion
   └── Save to local storage

4. Data Extraction
   ├── Extract text from PDF using pdfplumber
   ├── Send text to Mistral AI for structured parsing
   ├── Parse JSON response
   └── Return ProfileData object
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

## 🚀 Performance Considerations

### Caching Strategy

- **PDF Caching**: Reuses downloaded PDFs to avoid re-downloading
- **Profile Data Caching**: Stores extracted profile data
- **Session Reuse**: Maintains browser sessions for batch operations

### Rate Limiting

- **LinkedIn Respect**: Implements delays between requests
- **API Limits**: Respects Mistral AI rate limits
- **Batch Processing**: Optimizes multiple profile extraction

### Error Handling

- **Retry Logic**: Implements retry mechanisms for failed operations
- **Graceful Degradation**: Handles partial failures gracefully
- **Logging**: Comprehensive logging for debugging

## 🧪 Testing Strategy

### Unit Tests

- Test individual components in isolation
- Mock external dependencies (LinkedIn, Mistral AI)
- Validate data models and transformations

### Integration Tests

- Test complete workflows
- Validate API endpoints
- Test error scenarios

### End-to-End Tests

- Test with real LinkedIn profiles
- Validate complete message generation
- Test browser automation

## 🔄 Deployment

### Docker Deployment

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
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

## 🔮 Future Enhancements

### Planned Features

1. **Message Templates**: Pre-built templates for common scenarios
2. **A/B Testing**: Test different message variations
3. **Analytics**: Track message effectiveness
4. **Batch Processing**: Process multiple profiles simultaneously
5. **Web Tool Integration**: Enhanced company research capabilities

### Technical Improvements

1. **Async Optimization**: Improve concurrent processing
2. **Caching Layer**: Redis-based caching for better performance
3. **Queue System**: Background job processing
4. **API Versioning**: Support for multiple API versions
5. **Rate Limiting**: Implement request rate limiting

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

---

This architecture documentation provides a comprehensive overview of the Kold backend system. For specific implementation details, refer to the individual source files and their docstrings.
