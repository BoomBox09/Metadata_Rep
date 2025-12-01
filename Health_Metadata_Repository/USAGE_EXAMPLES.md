# Health Analyzer Usage Examples

This document provides practical examples of how to use the Health Data Companies Analyzer.

## Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set up environment variables**:
```bash
cp .env.template .env
# Edit .env with your API keys
```

3. **Install and start Ollama** (for step 2):
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull the Gemma model
ollama pull gemma2:27b

# Start Ollama server
ollama serve
```

## Basic Usage Examples

### 1. Check System Status
```bash
python main.py status
```

### 2. View Configuration
```bash
python main.py config-info
```

### 3. Run Individual Steps

**Step 1: Web Crawling**
```bash
python main.py crawl examples/companies.csv --output crawled_data.csv
```

**Step 2: Text Slimming**  
```bash
python main.py slim crawled_data.csv --output slimmed_data.csv
```

**Step 3: Table Generation**
```bash
python main.py analyze slimmed_data.csv --output final_results.csv
```

### 4. Run Complete Pipeline
```bash
# Use default settings
python main.py run-all examples/companies.csv

# With custom options
python main.py run-all examples/companies.csv --output-dir results --max-pages 20
```

## Advanced Usage

### Custom Configuration
```bash
# Enable verbose logging
python main.py --verbose run-all companies.csv

# Log to file
python main.py --log-file pipeline.log run-all companies.csv

# Custom output directory and page limits
python main.py run-all companies.csv --output-dir my_results --max-pages 50
```

### Environment Variables
```bash
# Override default settings
export MAX_PAGES_PER_COMPANY=25
export OLLAMA_MODEL=gemma2:9b
export OUTPUT_DIR=custom_output

python main.py run-all companies.csv
```

## Input File Format

Your companies CSV file should have the following format:

```csv
name,url
Philips Healthcare,https://www.philips.com/healthcare
Roche Digital Solutions,https://www.roche.com
Siemens Healthineers,https://www.siemens-healthineers.com
```

**Requirements:**
- Must have `name` and `url` columns
- URLs should include the protocol (`https://` or `http://`)
- Company names should be descriptive

## Output Files

The pipeline generates three files:

1. **`raw_crawled_data.csv`** - Raw content from websites
   - Columns: `company_name`, `url`, `domain`, `raw_markdown`

2. **`slimmed_text_data.csv`** - Filtered relevant content
   - Columns: `company_name`, `url`, `domain`, `original_length`, `slimmed_length`, `slimmed_text`

3. **`final_analysis_table.csv`** - Structured analysis results
   - 14 columns with extracted metadata (see README for full list)

## Troubleshooting Examples

### API Connection Issues
```bash
# Test with fake API keys
export FIRECRAWL_API_KEY="test_key"
export OPENAI_API_KEY="test_key"
python main.py status
```

### Ollama Issues
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama if not running
ollama serve

# Test with different model
export OLLAMA_MODEL=llama2:7b
python main.py status
```

### Large Dataset Processing
```bash
# Process in smaller batches
python main.py crawl large_companies.csv --max-pages 10
python main.py slim raw_crawled_data.csv
python main.py analyze slimmed_text_data.csv
```

### Resume from Specific Step
```bash
# If crawling completed but slimming failed
python main.py slim output/raw_crawled_data.csv
python main.py analyze output/slimmed_text_data.csv

# If only analysis failed
python main.py analyze output/slimmed_text_data.csv --output final_retry.csv
```

## Performance Tips

1. **Batch Processing**: Process companies in smaller batches for better memory management
2. **Page Limits**: Use `--max-pages` to control crawl depth vs speed
3. **Parallel Processing**: The pipeline automatically uses optimal concurrency
4. **Resume Capability**: Save intermediate files to resume from failures

## Error Recovery

```bash
# Check logs for issues
python main.py --verbose --log-file debug.log run-all companies.csv

# Process failed companies separately
grep "ERROR" debug.log  # Find failed companies
# Create new CSV with only failed companies
python main.py crawl failed_companies.csv
```

## Integration Examples

### As a Python Module
```python
from health_analyzer import WebCrawler, TextSlimmer, TableAnalyzer
from health_analyzer.config import config

# Load companies
companies = [{"name": "Test Co", "url": "https://example.com"}]

# Run individual steps
crawler = WebCrawler()
companies_data = crawler.crawl_companies(companies)

slimmer = TextSlimmer()
slimmed_data = slimmer.process_companies(companies_data)

analyzer = TableAnalyzer()
results = analyzer.process_companies(slimmed_data)
```

### Batch Processing Script
```python
import pandas as pd
from health_analyzer.crawler import load_companies_from_file

# Load and split large company list
all_companies = load_companies_from_file("large_list.csv")
batch_size = 10

for i in range(0, len(all_companies), batch_size):
    batch = all_companies[i:i+batch_size]
    batch_df = pd.DataFrame(batch)
    batch_df.to_csv(f"batch_{i//batch_size}.csv", index=False)
    print(f"Created batch_{i//batch_size}.csv with {len(batch)} companies")
```

This comprehensive pipeline provides a robust solution for analyzing European health data companies with proper error handling, logging, and modular architecture.