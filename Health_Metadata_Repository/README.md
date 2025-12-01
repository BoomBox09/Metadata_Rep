# Health Data Companies Analyzer

A modular 3-step LLM pipeline for analyzing European health data companies and generating structured metadata tables.

## Overview

This tool extracts detailed metadata about health data companies by:

1. **Web Crawling** - Using Firecrawl API to crawl up to 35 pages per company website
2. **Text Slimming** - Using Ollama (Gemma model) to extract only relevant content 
3. **Table Generation** - Using GPT-4 to create structured CSV output with 14 specific fields

## Features

- ✅ Modular, reusable Python architecture with proper classes
- ✅ Comprehensive CLI with individual step execution
- ✅ Configurable via environment variables
- ✅ Robust error handling and retry logic
- ✅ Progress tracking and detailed logging
- ✅ Controlled vocabularies for consistent data categorization
- ✅ Support for European health data companies

## Output Structure

The final CSV contains 14 columns for each company:

| Column | Description | Example Values |
|--------|-------------|----------------|
| Company Name | Extract from content or domain fallback | "Philips Healthcare" |
| Services Provided | Core health data services | "EHR analytics, patient monitoring" |
| Data Types Handled | Controlled vocabulary | "EHRs, Device Data, Imaging Data" |
| Data Categories Handled | Grouped categories | "Clinical, Demographics, Wellness" |
| Transparency Level | Data practice disclosure | "High/Medium/Low/Unknown" |
| Datasets Available | Whether datasets offered | "Yes/No/Unclear" |
| Dataset Description | Brief dataset summary | "Anonymized patient records" |
| Access Methods | How to access datasets | "API/Portal/Request/None" |
| Ease of Access | User-friendliness | "Easy/Moderate/Difficult/Unknown" |
| Monetisation Model | How datasets monetized | "Subscription/Free/Pay-per-use" |
| Clients and Partners | Mentioned partners | "NHS, hospitals, pharma companies" |
| Contact Method | Available contact options | "Email/Form/Phone/None" |
| Contact Here | Concrete contact info | "data@company.com" |
| Website Check | Website quality assessment | "Good/Average/Poor/Unknown" |

## Prerequisites

### API Keys Required
- **Firecrawl API Key** - For web crawling ([Get key](https://firecrawl.dev))
- **OpenAI API Key** - For GPT-4 analysis ([Get key](https://platform.openai.com))

### Local Services
- **Ollama** - For text slimming with Gemma model
  ```bash
  # Install Ollama
  curl -fsSL https://ollama.ai/install.sh | sh
  
  # Pull the Gemma model  
  ollama pull gemma2:27b
  
  # Start Ollama server
  ollama serve
  ```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd health_metadata_repository
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.template .env
   # Edit .env with your API keys
   ```

4. **Verify installation**
   ```bash
   python main.py status
   ```

## Usage

### Complete Pipeline (Recommended)

Run all 3 steps automatically:

```bash
python main.py run-all examples/companies.csv
```

With custom settings:
```bash
python main.py run-all examples/companies.csv --output-dir results --max-pages 20
```

### Individual Steps

**Step 1: Web Crawling**
```bash
python main.py crawl examples/companies.csv --output raw_data.csv
```

**Step 2: Text Slimming**  
```bash
python main.py slim raw_data.csv --output slimmed_data.csv
```

**Step 3: Table Generation**
```bash
python main.py analyze slimmed_data.csv --output final_table.csv
```

### CLI Options

```bash
# Get help
python main.py --help
python main.py crawl --help

# Enable verbose logging
python main.py --verbose run-all companies.csv

# Log to file
python main.py --log-file pipeline.log run-all companies.csv

# Check system status
python main.py status

# View configuration
python main.py config-info
```

## Input Format

Create a CSV file with company information:

```csv
name,url
Philips Healthcare,https://www.philips.com/healthcare
Roche Digital Solutions,https://www.roche.com
Siemens Healthineers,https://www.siemens-healthineers.com
```

See `examples/companies.csv` for a complete example with European health companies.

## Configuration

### Environment Variables

```bash
# API Keys (Required)
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma2:27b

# Processing Settings
MAX_PAGES_PER_COMPANY=35
BATCH_SIZE=5
OUTPUT_DIR=output
```

### Controlled Vocabularies

The system uses predefined vocabularies for consistency:

**Data Types**: EHRs, Genetic Data, Device Data, Imaging Data, Lab Results, Prescription Data, Clinical Trial Data, Biomarker Data, Wearable Data, Mental Health Data, Behavioral Data, Claims Data

**Data Categories**: Omics, Demographics, Clinical, Wellness, Administrative, Aggregate

**Transparency Levels**: High, Medium, Low, Unknown

**Access Methods**: API, Portal, Request, Unknown, None

## Architecture

```
health_analyzer/
├── __init__.py          # Package initialization
├── config.py            # Configuration management
├── models.py            # Pydantic data models
├── utils.py             # Utility functions
├── crawler.py           # Step 1: Web crawling with Firecrawl
├── slimmer.py           # Step 2: Text slimming with Ollama
├── analyzer.py          # Step 3: Table generation with GPT-4
└── cli.py               # Command-line interface
```

## Output Files

When running the complete pipeline, three files are generated:

1. **`raw_crawled_data.csv`** - Raw markdown content from websites
2. **`slimmed_text_data.csv`** - Filtered content relevant to analysis fields  
3. **`final_analysis_table.csv`** - Structured 14-column table (final output)

## Error Handling

- **Retry Logic**: Automatic retries for API failures
- **Graceful Fallbacks**: Continue processing even if some companies fail
- **Error Reporting**: Detailed logs and error tracking
- **Partial Results**: Save progress even with failures

## Performance

- **Parallel Processing**: Multiple operations where possible
- **Rate Limiting**: Respectful delays between API calls
- **Memory Efficient**: Streaming and chunked processing
- **Progress Tracking**: Real-time progress bars

## Troubleshooting

### Common Issues

**"Ollama connection failed"**
```bash
# Start Ollama service
ollama serve

# Verify model is available
ollama list
```

**"Firecrawl API error"**
- Check API key validity
- Verify account credits/limits
- Check network connectivity

**"OpenAI API error"**  
- Verify API key and credits
- Check rate limits
- Ensure GPT-4 access

**"No companies loaded"**
- Verify CSV format (name,url columns)
- Check file path
- Ensure URLs are properly formatted

### Debug Mode

Enable verbose logging for detailed troubleshooting:
```bash
python main.py --verbose --log-file debug.log run-all companies.csv
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Submit a pull request

## License

This project is released under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs for error details
3. Open an issue with reproduction steps