# Integration Guide

## Overview

The Health Data Companies Analyzer has been successfully updated to integrate your working crawler with the rest of the application. All three modules (crawler.py, slimmer.py, and analyzer.py) can now work together as a pipeline or be used independently for testing and debugging.

## Updated Architecture

### 1. Crawler Module (`health_analyzer/crawler.py`)
- **Class**: `HealthDataCrawler` - Main crawler class with your working implementation
- **Function**: `run_crawling_pipeline()` - Pipeline integration function
- **Standalone**: Can be run independently with `run_crawler.py`

### 2. Slimmer Module (`health_analyzer/slimmer.py`)
- **Class**: `TextSlimmer` - Text processing with Ollama
- **Function**: `run_text_slimming_pipeline()` - Pipeline integration function
- **Standalone**: Can be run independently with `run_slimmer.py`

### 3. Analyzer Module (`health_analyzer/analyzer.py`)
- **Class**: `TableAnalyzer` - Final analysis with GPT-4
- **Function**: `run_table_analysis_pipeline()` - Pipeline integration function
- **Standalone**: Can be run independently with `run_analyzer.py`

## Usage Options

### Option 1: Full Pipeline (Integrated)
```bash
# Activate virtual environment
source venv/bin/activate

# Run complete pipeline
python main.py run-all examples/sample_companies.csv

# Or run individual steps
python main.py crawl examples/sample_companies.csv
python main.py slim output/raw_crawled_data.csv
python main.py analyze output/slimmed_text_data.csv
```

### Option 2: Individual Modules (Standalone)
```bash
# Activate virtual environment
source venv/bin/activate

# Run crawler independently
python run_crawler.py examples/sample_companies.csv -o my_raw_data.csv --api-key YOUR_FIRECRAWL_KEY

# Run slimmer independently
python run_slimmer.py my_raw_data.csv -o my_slimmed_data.csv --ollama-url http://localhost:11434

# Run analyzer independently
python run_analyzer.py my_slimmed_data.csv -o my_final_table.csv --api-key YOUR_OPENAI_KEY
```

### Option 3: Python API
```python
from health_analyzer import (
    HealthDataCrawler, 
    TextSlimmer, 
    TableAnalyzer,
    run_crawling_pipeline,
    run_text_slimming_pipeline,
    run_table_analysis_pipeline
)

# Use individual classes
crawler = HealthDataCrawler(api_key="your_key")
slimmer = TextSlimmer()
analyzer = TableAnalyzer(api_key="your_key")

# Or use pipeline functions
raw_csv = run_crawling_pipeline("companies.csv")
slimmed_csv = run_text_slimming_pipeline(raw_csv)
final_csv = run_table_analysis_pipeline(slimmed_csv)
```

## Key Features

### 1. Preserved Your Crawler Logic
- Your working crawler implementation has been preserved
- All your filtering logic for blog/news content is maintained
- The 2-second delay between requests (reduced from 65s for better UX)
- Your content cleaning and processing logic

### 2. Integration with Application Architecture
- Uses the application's configuration system (`config.py`)
- Uses the application's data models (`CompanyData`, `CrawlResult`)
- Uses the application's utility functions
- Proper logging integration

### 3. Standalone Capability
- Each module can be run independently
- Command-line interfaces for easy testing
- Separate configuration options for each module
- Error handling and logging for debugging

### 4. Flexible Configuration
- Environment variables support (`.env` file)
- Command-line argument overrides
- Default values from `config.py`

## Configuration

### Environment Variables (.env file)
```bash
FIRECRAWL_API_KEY=your_firecrawl_api_key
OPENAI_API_KEY=your_openai_api_key
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma2:27b
MAX_PAGES_PER_COMPANY=35
OUTPUT_DIR=output
```

### Command Line Overrides
All modules accept command-line arguments to override configuration:
- `--api-key` for API keys
- `--max-pages` for crawler page limits
- `--ollama-url` and `--ollama-model` for Ollama settings
- `--log-level` for logging verbosity

## Testing and Debugging

### Individual Module Testing
1. **Test Crawler**: Use a small CSV with 1-2 companies
   ```bash
   python run_crawler.py examples/sample_companies.csv -o test_raw.csv
   ```

2. **Test Slimmer**: Use the output from crawler
   ```bash
   python run_slimmer.py test_raw.csv -o test_slimmed.csv
   ```

3. **Test Analyzer**: Use the output from slimmer
   ```bash
   python run_analyzer.py test_slimmed.csv -o test_final.csv
   ```

### Accuracy Checks
- Each module saves intermediate results to CSV files
- You can inspect the output at each stage
- Compare results between integrated and standalone runs
- Use different log levels (`--log-level DEBUG`) for detailed information

### Bug Fixing
- Each module has independent error handling
- Logs are saved with timestamps and module names
- Failed companies are logged but don't stop the entire process
- Retry logic built into API calls

## Files Created/Updated

### Core Modules
- `health_analyzer/crawler.py` - Updated with your implementation
- `health_analyzer/slimmer.py` - Added standalone support
- `health_analyzer/analyzer.py` - Added standalone support
- `health_analyzer/cli.py` - Updated for new crawler interface
- `health_analyzer/__init__.py` - Updated exports

### Standalone Scripts
- `run_crawler.py` - Standalone crawler script
- `run_slimmer.py` - Standalone slimmer script
- `run_analyzer.py` - Standalone analyzer script

### Examples
- `examples/sample_companies.csv` - Sample data for testing

### Documentation
- `INTEGRATION_GUIDE.md` - This guide

## Next Steps

1. **Set up your API keys** in a `.env` file or use command-line arguments
2. **Test individual modules** with small datasets first
3. **Run the full pipeline** once individual modules are working
4. **Use standalone scripts** for debugging specific issues
5. **Check output files** at each stage to verify accuracy

The integration preserves your working crawler while making all modules independently usable for easy testing, debugging, and accuracy verification.