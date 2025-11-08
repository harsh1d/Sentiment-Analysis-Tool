# Sentiment Analysis Tool

A comprehensive sentiment analysis application built with Python and Natural Language Processing (NLP) techniques. This tool provides multiple methods for analyzing text sentiment, including VADER, TextBlob, and optional Transformer models.

## Features

✨ **Multiple Analysis Methods**
- **VADER** (Valence Aware Dictionary and sEntiment Reasoner) - Fast and effective for social media text
- **TextBlob** - Simple and intuitive sentiment analysis with polarity and subjectivity scores
- **Transformer Models** (Optional) - State-of-the-art deep learning models for high accuracy

🎯 **Key Capabilities**
- Single text analysis
- Batch processing for multiple texts
- Consensus sentiment from multiple methods
- Confidence scores and detailed metrics
- User-friendly GUI application
- Command-line interface

📊 **Output Information**
- Sentiment classification (Positive, Negative, Neutral)
- Confidence scores
- Detailed polarity and subjectivity metrics
- Agreement percentage across methods

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download this project**
   ```bash
   cd "Sentitmnt Analysis Tool"
   ```

2. **Create a virtual environment (recommended)**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install required packages**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Download NLTK data** (automatically done on first run)
   ```python
   import nltk
   nltk.download('vader_lexicon')
   ```

## Usage

### Option 1: GUI Application (Recommended for beginners)

Run the graphical interface:
```powershell
python sentiment_gui.py
```

**GUI Features:**
- Text input area with placeholder examples
- Method selection (VADER, TextBlob, Transformer)
- Real-time analysis with colored results
- Clear and intuitive interface

### Option 2: Command Line

Run the main analyzer with examples:
```powershell
python sentiment_analyzer.py
```

### Option 3: Use in Your Own Code

```python
from sentiment_analyzer import SentimentAnalyzer

# Initialize analyzer
analyzer = SentimentAnalyzer(use_transformer=False)

# Analyze a single text
text = "I love this product! It's amazing!"
results = analyzer.analyze(text)

# Access results
print(f"Sentiment: {results['consensus']['sentiment']}")
print(f"Confidence: {results['consensus']['confidence']:.2%}")

# Analyze multiple texts
texts = ["Great product!", "Terrible experience", "It's okay"]
batch_results = analyzer.analyze_batch(texts)
```

### Option 4: Run Examples

See various usage examples:
```powershell
python examples.py
```

## Project Structure

```
Sentitmnt Analysis Tool/
│
├── sentiment_analyzer.py    # Core sentiment analysis module
├── sentiment_gui.py          # GUI application
├── examples.py               # Usage examples
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Analysis Methods Explained

### VADER (Valence Aware Dictionary and sEntiment Reasoner)
- **Best for:** Social media text, short informal text
- **Strengths:** Fast, handles emoticons, punctuation, capitalization
- **Output:** Compound score (-1 to +1), positive/neutral/negative proportions

### TextBlob
- **Best for:** General purpose sentiment analysis
- **Strengths:** Simple, intuitive, provides subjectivity score
- **Output:** Polarity (-1 to +1), Subjectivity (0 to 1)

### Transformer Models (DistilBERT)
- **Best for:** High-accuracy requirements
- **Strengths:** State-of-the-art accuracy, context-aware
- **Note:** Slower and requires more memory

## Examples

### Basic Analysis
```python
analyzer = SentimentAnalyzer()
result = analyzer.analyze("This is fantastic!")
# Output: {'sentiment': 'Positive', 'confidence': 0.85, ...}
```

### Batch Processing
```python
reviews = [
    "Excellent service!",
    "Very disappointed.",
    "It's okay, nothing special."
]
results = analyzer.analyze_batch(reviews)
```

### Using Specific Methods
```python
# Use only VADER
result = analyzer.analyze(text, methods='vader')

# Use only TextBlob
result = analyzer.analyze(text, methods='textblob')

# Use multiple specific methods
result = analyzer.analyze(text, methods=['vader', 'textblob'])
```

## Understanding Results

### Sentiment Classification
- **Positive**: Text expresses positive sentiment
- **Negative**: Text expresses negative sentiment
- **Neutral**: Text is neutral or mixed

### Confidence Scores
- **0.0 - 0.3**: Low confidence (uncertain)
- **0.3 - 0.6**: Medium confidence
- **0.6 - 1.0**: High confidence

### Agreement Percentage
When using multiple methods, this shows how many methods agreed on the final sentiment.

## Troubleshooting

### Issue: NLTK data not found
**Solution:** Run the analyzer once to automatically download required data, or manually:
```python
import nltk
nltk.download('vader_lexicon')
```

### Issue: Transformer model fails to load
**Solution:** This is optional. The tool works without transformers. If needed:
```powershell
pip install transformers torch --upgrade
```

### Issue: GUI doesn't start
**Solution:** Ensure tkinter is installed (usually comes with Python):
```powershell
python -m tkinter
```

## Performance Tips

1. **For faster analysis:** Use VADER or TextBlob only (disable Transformer)
2. **For batch processing:** Process texts in groups of 100-1000
3. **For accuracy:** Enable Transformer model (slower but more accurate)

## Dependencies

- **nltk** - Natural Language Toolkit
- **textblob** - Simple text processing
- **transformers** - Hugging Face transformers (optional)
- **torch** - PyTorch (required for transformers)
- **tkinter** - GUI framework (usually pre-installed)

## Use Cases

- 📱 **Social Media Monitoring**: Analyze tweets, posts, comments
- ⭐ **Product Review Analysis**: Understand customer sentiment
- 📧 **Customer Feedback**: Categorize support tickets
- 📊 **Market Research**: Analyze survey responses
- 🎬 **Content Analysis**: Evaluate movie/book reviews

## Limitations

- Works best with English text
- Sarcasm and irony may be misclassified
- Very short texts (1-2 words) may have lower accuracy
- Context-dependent meanings may vary

## Future Enhancements

- [ ] Multi-language support
- [ ] Sentiment trend visualization
- [ ] Export results to CSV/Excel
- [ ] API endpoint for web integration
- [ ] Advanced emotion detection (beyond positive/negative/neutral)

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open-source and available for educational purposes.

## Author

Created for ML SEM-5 Project

## Acknowledgments

- NLTK team for VADER sentiment analyzer
- TextBlob developers
- Hugging Face for transformer models
- Python community for excellent NLP libraries

---

**Happy Analyzing! 🎉**

For questions or issues, please check the troubleshooting section or review the examples.
