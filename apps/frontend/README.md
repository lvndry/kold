# Kold Frontend 🧊

> **Next.js-powered frontend for AI-driven LinkedIn cold message generation**

The Kold frontend is a modern, responsive web application built with Next.js 15 that provides an intuitive interface for generating personalized LinkedIn cold messages using AI.

## ✨ Key Features

- **🎨 Modern UI**: Beautiful, responsive design with Once UI System
- **⚡ Fast Performance**: Next.js 15 with App Router for optimal performance
- **📱 Mobile-First**: Responsive design that works on all devices
- **🔄 Real-time Updates**: Live message generation with loading states
- **📋 Copy-to-Clipboard**: Easy message copying functionality
- **🎯 Type Safety**: Full TypeScript support for better development experience
- **🌙 Dark/Light Mode**: Theme toggle for user preference
- **📊 SEO Optimized**: Built-in SEO features with Next.js

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- Bun (recommended) or npm
- Git

### Installation

1. **Clone and navigate to frontend**
   ```bash
   cd apps/frontend
   ```

2. **Install dependencies**
   ```bash
   bun install
   # or
   npm install
   ```

3. **Set up environment variables**

   Create a `.env.local` file:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. **Run the development server**
   ```bash
   bun dev
   # or
   npm run dev
   ```

5. **Open your browser**

   Navigate to `http://localhost:3000` to see the application!

## 📁 Project Structure

```
apps/frontend/
├── public/                          # Static assets
│   ├── images/                      # Image assets
│   ├── trademarks/                  # Logo files
│   └── og/                         # Open Graph images
├── src/
│   ├── app/                        # Next.js App Router
│   │   ├── about/                  # About page
│   │   ├── api/                    # API routes
│   │   ├── blog/                   # Blog pages
│   │   ├── credits/                # Credits page
│   │   ├── generate/               # Main generation page
│   │   ├── work/                   # Work/portfolio pages
│   │   ├── layout.tsx              # Root layout
│   │   ├── page.tsx                # Home page
│   │   └── globals.css             # Global styles
│   ├── components/                 # Reusable components
│   │   ├── about/                  # About page components
│   │   ├── blog/                   # Blog components
│   │   ├── work/                   # Work page components
│   │   ├── Header.tsx              # Navigation header
│   │   ├── Footer.tsx              # Footer component
│   │   ├── LoadingSteps.tsx        # Loading animation
│   │   ├── ThemeToggle.tsx         # Theme switcher
│   │   └── Tooltip.tsx             # Tooltip component
│   ├── resources/                  # Static resources
│   │   ├── content.tsx             # Content configuration
│   │   ├── icons.ts                # Icon definitions
│   │   └── once-ui.config.js       # Once UI configuration
│   └── utils/                      # Utility functions
│       ├── env.ts                  # Environment utilities
│       ├── formatDate.ts           # Date formatting
│       └── utils.ts                # General utilities
├── package.json                    # Dependencies and scripts
├── next.config.mjs                 # Next.js configuration
├── tsconfig.json                   # TypeScript configuration
└── biome.json                      # Biome configuration
```

## 🔧 Core Components

### 1. App Router Structure (`src/app/`)

The application uses Next.js 15 App Router for modern routing:

- **`layout.tsx`**: Root layout with providers and global styles
- **`page.tsx`**: Home page with hero section and features
- **`generate/page.tsx`**: Main message generation interface
- **`api/`**: API routes for backend communication

### 2. Message Generation Interface (`src/app/generate/page.tsx`)

The core feature of the application:

```typescript
interface GeneratePageProps {
  // Component props
}

export default function GeneratePage({}: GeneratePageProps) {
  const [profileUrl, setProfileUrl] = useState("");
  const [selectedType, setSelectedType] = useState<MessageType>("cold_introduction");
  const [isLoading, setIsLoading] = useState(false);
  const [generatedMessage, setGeneratedMessage] = useState<string | null>(null);

  // Message generation logic
}
```

**Features:**
- LinkedIn URL input validation
- Message type selection (Cold Introduction, Hiring, Job Seeking)
- Real-time loading states with animated steps
- Generated message display with copy functionality
- Error handling and user feedback

### 3. Once UI System Integration

The application uses Once UI System for consistent, beautiful components:

```typescript
import {
  Button,
  Column,
  Flex,
  Heading,
  Input,
  RevealFx,
  Schema,
  Tag,
  Text
} from "@once-ui-system/core";
```

**Key Components Used:**
- **Layout**: `Column`, `Flex` for responsive layouts
- **Typography**: `Heading`, `Text` for consistent text styling
- **Interactive**: `Button`, `Input`, `Tag` for user interactions
- **Animation**: `RevealFx` for smooth animations
- **SEO**: `Schema` for structured data

### 4. Loading Animation (`src/components/LoadingSteps.tsx`)

Custom loading component that shows the message generation process:

```typescript
interface LoadingStep {
  id: string;
  text: string;
  icon: string;
}

interface LoadingStepsProps {
  steps: LoadingStep[];
  interval?: number;
}
```

**Steps:**
1. 🔍 Analyzing LinkedIn profile
2. 📚 Researching background and experience
3. ✍️ Crafting personalized message
4. ✨ Polishing and optimizing
5. 🎯 Finalizing your message

## 🎨 Design System

### Once UI System

The application leverages Once UI System for a consistent, professional design:

- **Typography**: Consistent font hierarchy and spacing
- **Colors**: Semantic color system with dark/light mode support
- **Spacing**: Systematic spacing scale for consistent layouts
- **Components**: Pre-built, accessible components
- **Animations**: Smooth, performant animations

### Theme Support

- **Light Mode**: Clean, professional appearance
- **Dark Mode**: Easy on the eyes for extended use
- **System Preference**: Automatically follows user's system preference
- **Manual Toggle**: User can override system preference

## 🔄 Data Flow

### Message Generation Flow

```
1. User Input
   ├── Enter LinkedIn profile URL
   ├── Select message type
   └── Click "Generate Message"

2. Frontend Processing
   ├── Validate input
   ├── Show loading animation
   └── Send API request

3. API Communication
   ├── POST /api/kold/message
   ├── Include profile URL and message type
   └── Handle response/errors

4. Result Display
   ├── Show generated message
   ├── Provide copy functionality
   └── Allow regeneration
```

### API Integration

```typescript
// API call to backend
const response = await fetch("/api/kold/message", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    profile_url: profileUrl.trim().toLowerCase(),
    type: selectedType,
  }),
});
```

## 🛠️ Development

### Code Quality Tools

```bash
# Lint code
bun run lint

# Type check
bun run type-check

# Format code
bun run format

# Build for production
bun run build
```

### Development Server

```bash
# Start development server
bun dev

# Build and start production server
bun run build
bun run start
```

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | Yes |

## 🚀 Deployment

### Vercel Deployment (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Static Export

```bash
# Build static files
bun run build
bun run export

# Serve static files
npx serve out/
```

### Docker Deployment

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

## 📱 Responsive Design

The application is built with a mobile-first approach:

- **Mobile**: Optimized for phones and tablets
- **Desktop**: Enhanced experience for larger screens
- **Touch-Friendly**: Large touch targets for mobile users
- **Keyboard Accessible**: Full keyboard navigation support

## 🔍 SEO Optimization

Built-in SEO features with Next.js:

- **Meta Tags**: Dynamic meta tags for each page
- **Open Graph**: Social media sharing optimization
- **Structured Data**: JSON-LD schema markup
- **Sitemap**: Automatic sitemap generation
- **Robots.txt**: Search engine crawling optimization

## 🧪 Testing

### Testing Strategy

```bash
# Run tests (when implemented)
bun test

# Run tests with coverage
bun test --coverage

# Run E2E tests
bun run test:e2e
```

### Testing Tools

- **Jest**: Unit and integration testing
- **React Testing Library**: Component testing
- **Playwright**: End-to-end testing
- **MSW**: API mocking

## 📊 Performance

### Optimization Features

- **Next.js 15**: Latest performance optimizations
- **Image Optimization**: Automatic image optimization
- **Code Splitting**: Automatic code splitting
- **Bundle Analysis**: Bundle size monitoring
- **Lighthouse**: Performance monitoring

### Performance Metrics

- **First Contentful Paint**: <1.5s
- **Largest Contentful Paint**: <2.5s
- **Cumulative Layout Shift**: <0.1
- **First Input Delay**: <100ms

## 🐛 Troubleshooting

### Common Issues

1. **API Connection Errors**
   - Check `NEXT_PUBLIC_API_URL` environment variable
   - Verify backend server is running
   - Check CORS configuration

2. **Build Errors**
   - Clear `.next` directory
   - Reinstall dependencies
   - Check TypeScript errors

3. **Styling Issues**
   - Verify Once UI System installation
   - Check CSS imports
   - Clear browser cache

## 📚 API Routes

### Internal API Routes

- **`/api/kold/message`**: Proxy to backend message generation
- **`/api/kold/ping`**: Health check endpoint
- **`/api/og/generate`**: Open Graph image generation

## 🙏 Acknowledgments

We'd like to thank the following amazing libraries and tools that make this project possible:

### Core Framework

- **[Next.js 15](https://nextjs.org/)** - The React framework for production with App Router
- **[React 19](https://react.dev/)** - The library for building user interfaces
- **[TypeScript](https://www.typescriptlang.org/)** - Typed JavaScript at scale

### Design System & UI

- **[Once UI System](https://once-ui.com/)** - Beautiful, accessible design system for modern web applications
- **[React Icons](https://react-icons.github.io/react-icons/)** - Popular icon library for React
- **[Sass](https://sass-lang.com/)** - CSS with superpowers

### Development Tools

- **[Bun](https://bun.sh/)** - Fast all-in-one JavaScript runtime and toolkit
- **[ESLint](https://eslint.org/)** - Pluggable JavaScript linter
- **[Biome](https://biomejs.dev/)** - Fast formatter and linter for web projects

### Content & Markdown

- **[MDX](https://mdxjs.com/)** - Markdown for the component era
- **[Gray Matter](https://github.com/jonschlinkert/gray-matter)** - Parse front-matter from a string or file
- **[React Markdown](https://github.com/remarkjs/react-markdown)** - Markdown component for React

### Utilities

- **[Classnames](https://github.com/JedWatson/classnames)** - A simple utility for conditionally joining classNames together
- **[Cookie](https://github.com/jshttp/cookie)** - HTTP server cookie parsing and serialization

### Deployment & Infrastructure

- **[Vercel](https://vercel.com/)** - Platform for frontend frameworks and static sites
- **[Docker](https://www.docker.com/)** - Containerization platform

---

*This frontend provides a beautiful, intuitive interface for the Kold application, making it easy for users to generate personalized LinkedIn cold messages. The combination of modern React patterns, Once UI System, and Next.js optimizations creates a delightful user experience.*

For more detailed information about the backend, see [../backend/README.md](../backend/README.md).
