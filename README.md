# Kold 🧊

> **AI-Powered LinkedIn Cold Message Generator**

Kold is an intelligent application that generates personalized cold messages for LinkedIn profiles. It uses AI to analyze LinkedIn profiles and create compelling, professional messages tailored to your specific needs.

## ✨ Features

- **🔍 Profile Analysis**: Automatically extracts and analyzes LinkedIn profile data
- **🤖 AI-Powered Generation**: Uses Mistral AI to create personalized messages
- **📝 Multiple Message Types**:
  - Cold Introduction
  - Hiring Messages (coming soon)
  - Job Seeking Messages (coming soon)
  - Partnership Proposals (coming soon)
  - Sales Outreach (coming soon)
  - Event Invitations (coming soon)
  - Mentorship Requests (coming soon)
- **🎨 Modern UI**: Beautiful, responsive interface built with Next.js
- **⚡ Fast API**: High-performance backend with FastAPI
- **🔒 Secure**: Handles LinkedIn credentials securely

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ and npm/bun
- Python 3.11+ and uv
- LinkedIn account credentials
- Mistral AI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/kold.git
   cd kold
   ```

2. **Set up the backend**
   ```bash
   cd apps/backend
   uv venv
   source .venv/bin/activate
   uv pip install -e .
   ```

3. **Set up the frontend**
   ```bash
   cd apps/frontend
   bun install
   ```

4. **Configure environment variables**

   Create `.env` files in both `apps/backend/` and `apps/frontend/`:

   **Backend (.env):**
   ```env
   LINKEDIN_EMAIL=your-linkedin-email@example.com
   LINKEDIN_PASSWORD=your-linkedin-password
   MISTRAL_API_KEY=your-mistral-api-key
   ```

   **Frontend (.env):**
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

5. **Run the development servers**

   **Backend:**
   ```bash
   cd apps/backend
  uv run main.py
   ```

   **Frontend:**
   ```bash
   cd apps/frontend
   bun dev
   ```

6. **Open your browser**

   Navigate to `http://localhost:3000/generate` to start generating cold messages!

## 📖 Usage

1. **Enter a LinkedIn Profile URL**
   - Paste any LinkedIn profile URL (e.g., `https://linkedin.com/in/john-doe`)

2. **Select Message Type**
   - **Cold Introduction**: Introduce yourself to someone new
   - **Hiring**: Looking to hire someone (coming soon)
   - **Job Seeking**: Looking for job opportunities (coming soon)

3. **Generate Your Message**
   - Click "Generate Message" and wait for the AI to analyze the profile
   - The system will extract profile data and create a personalized message

4. **Copy and Use**
   - Copy the generated message to your clipboard
   - Use it on LinkedIn or other professional platforms

## 🏗️ Architecture

Kold is built as a monorepo with two main applications:

### Backend (`apps/backend/`)
- **FastAPI** web framework
- **Playwright** for LinkedIn automation
- **Mistral AI** for message generation
- **PDF extraction** for profile data

📖 **Documentation**: See [apps/backend/README.md](apps/backend/README.md) for detailed backend documentation.

### Frontend (`apps/frontend/`)
- **Next.js 15** with App Router
- **Once UI System** for components
- **TypeScript** for type safety
- **Sass** for styling

📖 **Documentation**: See [apps/frontend/README.md](apps/frontend/README.md) for detailed frontend documentation.

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `LINKEDIN_EMAIL` | Your LinkedIn email | Yes |
| `LINKEDIN_PASSWORD` | Your LinkedIn password | Yes |
| `MISTRAL_API_KEY` | Mistral AI API key | Yes |

### API Endpoints

- `POST /kold/message` - Generate cold message
- `GET /kold/ping` - Health check
- `POST /kold/auth/authenticate` - Authentication


## 🗺️ Roadmap

### Current Challenge: LinkedIn Automation Limitations

LinkedIn has implemented increasingly strict measures to prevent automated access to their platform:

- **Bot Detection**: Advanced systems that identify automated browsers
- **Rate Limiting**: Strict limits on profile access and data extraction
- **CAPTCHA Challenges**: Frequent verification requests
- **Account Suspension**: Risk of account bans for automated behavior
- **API Restrictions**: Limited official API access for profile data

### Solution: Chrome Extension Approach

To overcome these limitations and provide a better user experience, we're planning to transform Kold into a **Chrome extension** that works directly within the user's browser:

#### 🎯 Benefits of Chrome Extension Approach

- **🔒 User Credentials**: Users provide their own LinkedIn credentials, eliminating bot detection
- **🚀 Direct Access**: No need for browser automation - works natively in LinkedIn
- **⚡ Faster Performance**: No network overhead for profile access
- **🛡️ Better Security**: Credentials stay on user's device
- **📱 Seamless UX**: Works directly on LinkedIn profiles
- **🔄 Real-time Data**: Access to live profile information
- **📊 Enhanced Features**: Can integrate with LinkedIn's native UI

#### 🏗️ Technical Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Chrome        │    │   Content       │    │   Background    │
│   Extension     │◄──►│   Script        │◄──►│   Script        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   Mistral AI    │
                       │   (LLM API)     │
                       └─────────────────┘
```

#### 🔄 Alternative Approaches

We're also exploring alternative technical approaches to overcome LinkedIn's automation limitations:

**Option 1: Chrome Extension (Current Focus)**
- Direct browser integration
- User-provided credentials
- Real-time profile access

**Option 2: Enhanced Backend Scraping**
- Integrate with [linkedin_scraper](https://github.com/joeyism/linkedin_scraper) library
- Leverage existing open-source solution
- Benefits:
  - Mature, well-maintained library
  - Supports Person, Company, and Job scraping
  - Handles authentication and session management
  - Extensive community support and contributions
  - Built-in rate limiting and error handling
- Considerations:
  - Still subject to LinkedIn's anti-automation measures
  - Requires careful implementation to avoid detection
  - May need additional proxy/rotation strategies

### 🚀 Development Roadmap

#### Phase 1: Foundation (Weeks 1-2)
- [ ] **Chrome Extension Setup**
  - Create extension manifest and basic structure
  - Set up development environment
  - Implement basic UI components

- [ ] **LinkedIn Integration**
  - Develop content script for LinkedIn profile pages
  - Extract profile data directly from DOM
  - Handle different LinkedIn page layouts

#### Phase 2: Core Features (Weeks 3-4)
- [ ] **Profile Data Extraction**
  - Parse LinkedIn profile information
  - Extract name, company, experience, skills
  - Handle dynamic content loading
  - **Alternative: Integrate [linkedin_scraper](https://github.com/joeyism/linkedin_scraper)**
    - Leverage mature scraping library with 3.3k+ stars
    - Support for Person, Company, and Job data extraction
    - Built-in authentication and session management
    - Community-tested reliability and maintenance

- [ ] **Message Generation**
  - Integrate with existing Mistral AI backend
  - Implement message type selection
  - Generate personalized messages

#### Phase 3: User Experience (Weeks 5-6)
- [ ] **Extension UI**
  - Design intuitive popup interface
  - Add message type selection
  - Implement copy-to-clipboard functionality

- [ ] **Settings & Configuration**
  - User preferences panel
  - API key management
  - Message customization options

#### Phase 4: Advanced Features (Weeks 7-8)
- [ ] **Message Templates**
  - Pre-built templates for common scenarios
  - Custom template creation
  - Template sharing capabilities

- [ ] **Enhanced Message Types**
  - **Partnership Proposals**: For business collaborations, joint ventures, and strategic alliances
  - **Sales Outreach**: Product demos, service offerings, and B2B sales
  - **Event Invitations**: Conference invites, networking events, and webinars
  - **Mentorship Requests**: Career guidance, skill development, and professional advice
  - **Investor Outreach**: Funding requests, pitch meetings, and investment opportunities
  - **Content Collaboration**: Guest posting, podcast appearances, and co-creation
  - **Speaking Opportunities**: Conference presentations, workshops, and panel discussions

- [ ] **Analytics & Insights**
  - Track message effectiveness
  - User engagement metrics
  - Performance optimization

#### Phase 5: Polish & Launch (Weeks 9-10)
- [ ] **Testing & Quality Assurance**
  - Comprehensive testing across different LinkedIn layouts
  - Performance optimization
  - Security audit

- [ ] **Chrome Web Store**
  - Prepare store listing
  - Create promotional materials
  - Submit for review

### 🎯 Success Metrics

- **User Adoption**: 1000+ Chrome Web Store installs in first month
- **Message Generation**: 10,000+ messages generated monthly
- **User Retention**: 70%+ active users after 30 days
- **Performance**: <2 second message generation time
- **Accuracy**: 95%+ successful profile data extraction

### 🤝 Community Involvement

We welcome community contributions to this roadmap:

- **Feature Requests**: Suggest new message types or templates
- **UI/UX Design**: Help design the extension interface
- **Testing**: Beta test the extension on different LinkedIn layouts
- **Documentation**: Help create user guides and tutorials

---

*This roadmap represents our vision for making Kold more accessible, reliable, and user-friendly. The Chrome extension approach will solve the current LinkedIn limitations while providing a superior user experience.*

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is for educational and professional networking purposes only. Please:

- Respect LinkedIn's Terms of Service
- Use responsibly and ethically
- Don't spam or harass users
- Comply with applicable laws and regulations

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/kold/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/kold/discussions)
- **Email**: lvndry@proton.me

## 🙏 Acknowledgments

- [Mistral AI](https://mistral.ai/) for AI capabilities
- [Playwright](https://playwright.dev/) for browser automation
- [FastAPI](https://fastapi.tiangolo.com/) for the backend framework
- [Next.js](https://nextjs.org/) for the frontend framework
- [Once UI System](https://once-ui.com/) for the beautiful design system

---

Made with ❤️ by [lvndry](https://github.com/lvndry)
