# Contributing to Kold 🔥

Thank you for your interest in contributing to Kold! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

We welcome contributions from the community! Here are the main ways you can help:

### 🐛 Report Bugs

- Use the [GitHub Issues](https://github.com/yourusername/kold/issues) page
- Include a clear description of the bug
- Provide steps to reproduce the issue
- Include your environment details (OS, browser, etc.)

### 💡 Suggest Features

- Use the [GitHub Discussions](https://github.com/yourusername/kold/discussions) page
- Describe the feature you'd like to see
- Explain why it would be useful
- Consider implementation complexity

### 🔧 Submit Code Changes

1. **Fork the repository**
2. **Create a feature branch**
3. **Make your changes**
4. **Test your changes**
5. **Submit a pull request**

## 🛠️ Development Setup

### Prerequisites

- Python 3.11+ and uv
- Node.js 18+
- Git
- LinkedIn account (for testing)
- Mistral AI API key

### Local Development

1. **Clone your fork**
   ```bash
   git clone https://github.com/yourusername/kold.git
   cd kold
   ```

2. **Set up the backend**
   ```bash
   cd apps/backend
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```

3. **Set up the frontend**
   ```bash
   cd ../frontend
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

5. **Start development servers**

   **Backend:**
   ```bash
   cd apps/backend
   uvicorn main:app --reload --port 8000
   ```

   **Frontend:**
   ```bash
   cd apps/frontend
   bun dev
   ```

## 📝 Code Style Guidelines

### Python (Backend)

- **Formatting**: Use [Black](https://black.readthedocs.io/) with 88 character line length
- **Linting**: Use [Ruff](https://ruff.rs/) for linting
- **Type Checking**: Use [MyPy](https://mypy.readthedocs.io/) for type checking
- **Imports**: Use [isort](https://pycqa.github.io/isort/) for import sorting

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

### TypeScript/JavaScript (Frontend)

- **Formatting**: Use Prettier (configured in the project)
- **Linting**: Use ESLint with Next.js configuration
- **Type Checking**: Use TypeScript

```bash
# Format and lint
bun run lint

# Type check
bun run type-check
```

### General Guidelines

- **Commit Messages**: Use conventional commits format
  - `feat: add new feature`
  - `fix: resolve bug`
  - `docs: update documentation`
  - `style: format code`
  - `refactor: restructure code`
  - `test: add tests`
  - `chore: maintenance tasks`

- **Code Comments**: Write clear, concise comments
- **Function Names**: Use descriptive, camelCase names
- **Variable Names**: Use descriptive, snake_case (Python) or camelCase (TypeScript)

## 🧪 Testing

### Backend Testing

```bash
cd apps/backend

# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_linkedin_extractor.py

# Run tests with verbose output
pytest -v
```

### Frontend Testing

```bash
cd apps/frontend

# Run tests (when implemented)
bun test

# Run tests with coverage
bun test --coverage
```

### Writing Tests

- Write tests for new features
- Ensure good test coverage
- Use descriptive test names
- Test both success and error cases

## 🔄 Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clean, well-documented code
   - Add tests for new functionality
   - Update documentation if needed

3. **Test your changes**
   ```bash
# Backend
cd apps/backend
uv run pytest
uv run ruff check src/
uv run mypy src/

# Frontend
cd apps/frontend
bun run lint
bun run build
```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a pull request**
   - Use the PR template
   - Describe your changes clearly
   - Link any related issues
   - Request reviews from maintainers

## 📋 Pull Request Template

When creating a pull request, please use this template:

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] I have tested my changes locally
- [ ] I have added tests for new functionality
- [ ] All tests pass

## Checklist
- [ ] My code follows the style guidelines
- [ ] I have performed a self-review of my code
- [ ] I have commented my code where necessary
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works

## Screenshots (if applicable)
Add screenshots to help explain your changes

## Additional Notes
Any additional information or context
```

## 🏷️ Issue Labels

We use the following labels to categorize issues:

- `bug` - Something isn't working
- `enhancement` - New feature or request
- `documentation` - Improvements or additions to documentation
- `good first issue` - Good for newcomers
- `help wanted` - Extra attention is needed
- `question` - Further information is requested
- `wontfix` - This will not be worked on

## 🚀 Release Process

1. **Version bump**: Update version numbers in relevant files
2. **Changelog**: Update CHANGELOG.md with new features/fixes
3. **Tag release**: Create a new git tag
4. **Deploy**: Deploy to production
5. **Announce**: Create a GitHub release

## 📞 Getting Help

If you need help with contributing:

- **Issues**: [GitHub Issues](https://github.com/yourusername/kold/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/kold/discussions)
- **Email**: lvndry@proton.me

## 🙏 Recognition

Contributors will be recognized in:

- The project README
- Release notes
- GitHub contributors page

## 📄 License

By contributing to Kold, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Kold! 🎉
