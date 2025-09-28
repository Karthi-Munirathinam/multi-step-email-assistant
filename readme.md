# Email Assistant 📧

A sophisticated multi-step email generation pipeline built with LangChain and OpenAI that creates professional emails, generates summaries, and formats them appropriately based on user input.

## 🌟 Features

- **Multi-step Pipeline**: Three-stage email processing (Generate → Summarize → Format)
- **Tone Control**: Support for formal and casual email tones
- **Word Limit Management**: Configurable word limits for email content
- **Professional Formatting**: Automatic email formatting with appropriate signatures
- **Summary Generation**: Automatic summarization of generated emails
- **Structured Logging**: Comprehensive logging throughout the pipeline
- **Type Safety**: Full Pydantic model validation and type hints

## 🏗️ Architecture

The application follows a modular pipeline architecture:

```
Email Input → Generate Email → Summarize Email → Format Email → Final Output
```

### Pipeline Steps

1. **Generate**: Creates email content based on input parameters using OpenAI's GPT model
2. **Summarize**: Generates a concise summary of the email content
3. **Format**: Applies proper formatting, signatures, and structure to the final email

## 📁 Project Structure

```
email-assistant/
├── src/
│   ├── __init__.py              # Main package initialization
│   ├── app.py                   # CLI application entry point
│   ├── config.py                # Configuration and settings
│   ├── llm.py                   # LLM initialization and management
│   ├── logger.py                # Logging configuration
│   ├── pipelines/
│   │   ├── __init__.py          # Pipeline package initialization
│   │   ├── email_assistant.py   # Main pipeline orchestration
│   │   └── steps/
│   │       ├── __init__.py      # Steps package initialization
│   │       ├── generate.py      # Email generation step
│   │       ├── summarize.py     # Email summarization step
│   │       └── format.py        # Email formatting step
│   └── utils/
│       ├── parsers.py           # Response parsing utilities
│       └── typing.py            # Pydantic models and type definitions
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API key

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd email-assistant
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:

   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o-mini  # Optional, defaults to gpt-4o-mini
   OPENAI_TEMPERATURE=0      # Optional, defaults to 0
   ```

### Usage

Run the email assistant from the command line:

```bash
python -m src.app --subject "Meeting Request" --email_input "I need to schedule a meeting with the team to discuss the new project requirements" --recipient "john.doe@company.com" --tone "formal" --word_limit 200
```

#### Command Line Arguments

- `--subject` (required): Email subject line
- `--email_input` (required): The main content/context for the email
- `--recipient` (optional): Email recipient name/address
- `--tone` (optional): Email tone - "formal" or "casual" (default: "formal")
- `--word_limit` (optional): Maximum word count for the email (default: 150)

#### Example Usage

**Formal Business Email:**

```bash
python -m src.app \
  --subject "Project Update Request" \
  --email_input "Need to provide quarterly progress report for the AI initiative" \
  --recipient "manager@company.com" \
  --tone "formal" \
  --word_limit 200
```

**Casual Team Email:**

```bash
python -m src.app \
  --subject "Team Lunch" \
  --email_input "Let's organize a team lunch next Friday to celebrate completing the sprint" \
  --recipient "team@company.com" \
  --tone "casual" \
  --word_limit 100
```

## 📊 Output Format

The application outputs a structured JSON response containing:

```json
{
  "subject": "Email subject line",
  "email_input": "Original input context",
  "recipient": "Recipient information",
  "body": "Formatted email body with signature",
  "signature": "AI Assistant",
  "summary": "AI-generated summary of the email content"
}
```

## 🔧 Configuration

The application can be configured through environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |
| `OPENAI_MODEL` | OpenAI model to use | `gpt-4o-mini` |
| `OPENAI_TEMPERATURE` | Model temperature (0-2) | `0` |

## 🏛️ Core Components

### Models (Pydantic)

- **EmailInput**: Input validation and structure
- **EmailDraft**: Generated email content
- **EmailSummary**: Email summary data
- **FormattedEmail**: Final formatted email output

### Pipeline Steps

1. **Generate Step** (`src/pipelines/steps/generate.py`)
   - Uses ChatPromptTemplate for structured prompts
   - Integrates with OpenAI's chat models
   - Handles tone and word limit constraints

2. **Summarize Step** (`src/pipelines/steps/summarize.py`)
   - Creates concise summaries of email content
   - Uses separate LLM chain for summarization

3. **Format Step** (`src/pipelines/steps/format.py`)
   - Applies professional formatting
   - Adds appropriate signatures based on tone
   - Structures final email output

### Utilities

- **Logger**: Structured logging with timestamps and levels
- **Parsers**: LangChain response parsing utilities
- **Config**: Environment-based configuration management

## 🧪 Development

### Code Structure

The codebase follows clean architecture principles:

- **Separation of Concerns**: Each component has a single responsibility
- **Type Safety**: Full type hints and Pydantic validation
- **Logging**: Comprehensive logging throughout the pipeline
- **Modularity**: Easy to extend with new pipeline steps

### Adding New Pipeline Steps

1. Create a new step in `src/pipelines/steps/`
2. Define input/output Pydantic models in `src/utils/typing.py`
3. Integrate the step in `src/pipelines/email_assistant.py`
4. Update the main pipeline function

## 📦 Dependencies

- **langchain-core**: Core LangChain functionality
- **langchain-openai**: OpenAI integration for LangChain
- **pydantic**: Data validation and settings management
- **python-dotenv**: Environment variable management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔮 Future Enhancements

- [ ] Support for multiple email templates
- [ ] Integration with email service providers (Gmail, Outlook)
- [ ] Web interface for easier interaction
- [ ] Batch email processing
- [ ] Custom prompt templates
- [ ] Email scheduling capabilities
- [ ] Multi-language support
- [ ] Email analytics and metrics

## 📞 Support

For questions, issues, or contributions, please open an issue on GitHub or contact the maintainers.

---

**Built with ❤️ using LangChain and OpenAI**
