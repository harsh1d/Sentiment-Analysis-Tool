"""
Sentiment Analysis Tool
A comprehensive sentiment analysis module using multiple NLP techniques
"""

import nltk
from textblob import TextBlob
from nltk.sentiment import SentimentIntensityAnalyzer
from transformers import pipeline
import warnings
warnings.filterwarnings('ignore')


class SentimentAnalyzer:
    """
    A class for performing sentiment analysis using multiple methods:
    - VADER (Valence Aware Dictionary and sEntiment Reasoner)
    - TextBlob
    - Transformers (DistilBERT)
    """
    
    def __init__(self, use_transformer=False):
        """
        Initialize the sentiment analyzer
        
        Args:
            use_transformer (bool): Whether to load transformer model (slower but more accurate)
        """
        self.use_transformer = use_transformer
        
        # Download required NLTK data
        try:
            nltk.data.find('vader_lexicon')
        except LookupError:
            print("Downloading VADER lexicon...")
            nltk.download('vader_lexicon', quiet=True)
        
        # Initialize VADER
        self.vader_analyzer = SentimentIntensityAnalyzer()
        
        # Initialize transformer model if requested
        self.transformer_analyzer = None
        if use_transformer:
            try:
                print("Loading transformer model (this may take a moment)...")
                self.transformer_analyzer = pipeline(
                    "sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english"
                )
                print("Transformer model loaded successfully!")
            except Exception as e:
                print(f"Warning: Could not load transformer model: {e}")
                self.use_transformer = False
    
    def analyze_vader(self, text):
        """
        Analyze sentiment using VADER
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores and classification
        """
        scores = self.vader_analyzer.polarity_scores(text)
        
        # Classify based on compound score
        if scores['compound'] >= 0.05:
            sentiment = 'Positive'
        elif scores['compound'] <= -0.05:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        return {
            'method': 'VADER',
            'sentiment': sentiment,
            'scores': scores,
            'confidence': abs(scores['compound'])
        }
    
    def analyze_textblob(self, text):
        """
        Analyze sentiment using TextBlob
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores and classification
        """
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Classify based on polarity
        if polarity > 0.1:
            sentiment = 'Positive'
        elif polarity < -0.1:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        return {
            'method': 'TextBlob',
            'sentiment': sentiment,
            'polarity': polarity,
            'subjectivity': subjectivity,
            'confidence': abs(polarity)
        }
    
    def analyze_transformer(self, text):
        """
        Analyze sentiment using Transformer model
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: Sentiment scores and classification
        """
        if not self.transformer_analyzer:
            return None
        
        try:
            # Truncate text if too long
            max_length = 512
            if len(text.split()) > max_length:
                text = ' '.join(text.split()[:max_length])
            
            result = self.transformer_analyzer(text)[0]
            
            return {
                'method': 'Transformer',
                'sentiment': result['label'].capitalize(),
                'confidence': result['score']
            }
        except Exception as e:
            print(f"Error in transformer analysis: {e}")
            return None
    
    def analyze(self, text, methods='all'):
        """
        Perform sentiment analysis using specified methods
        
        Args:
            text (str): Text to analyze
            methods (str or list): Methods to use ('all', 'vader', 'textblob', 'transformer', or list)
            
        Returns:
            dict: Results from all requested methods
        """
        if not text or not text.strip():
            return {'error': 'Empty text provided'}
        
        results = {}
        
        # Determine which methods to use
        if methods == 'all':
            methods_list = ['vader', 'textblob']
            if self.use_transformer:
                methods_list.append('transformer')
        elif isinstance(methods, str):
            methods_list = [methods]
        else:
            methods_list = methods
        
        # Run analyses
        if 'vader' in methods_list:
            results['vader'] = self.analyze_vader(text)
        
        if 'textblob' in methods_list:
            results['textblob'] = self.analyze_textblob(text)
        
        if 'transformer' in methods_list and self.use_transformer:
            transformer_result = self.analyze_transformer(text)
            if transformer_result:
                results['transformer'] = transformer_result
        
        # Add consensus if multiple methods used
        if len(results) > 1:
            results['consensus'] = self._get_consensus(results)
        
        return results
    
    def _get_consensus(self, results):
        """
        Get consensus sentiment from multiple methods
        
        Args:
            results (dict): Results from multiple methods
            
        Returns:
            dict: Consensus sentiment
        """
        sentiments = []
        confidences = []
        
        for method, result in results.items():
            if method != 'consensus' and 'sentiment' in result:
                sentiments.append(result['sentiment'])
                confidences.append(result.get('confidence', 0.5))
        
        # Simple voting system
        from collections import Counter
        sentiment_counts = Counter(sentiments)
        consensus_sentiment = sentiment_counts.most_common(1)[0][0]
        
        # Average confidence
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        
        return {
            'sentiment': consensus_sentiment,
            'confidence': avg_confidence,
            'agreement': sentiment_counts[consensus_sentiment] / len(sentiments)
        }
    
    def analyze_batch(self, texts, methods='all'):
        """
        Analyze multiple texts
        
        Args:
            texts (list): List of texts to analyze
            methods (str or list): Methods to use
            
        Returns:
            list: Results for each text
        """
        return [self.analyze(text, methods) for text in texts]


def main():
    """Example usage of the SentimentAnalyzer"""
    # Initialize analyzer
    print("Initializing Sentiment Analyzer...")
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    # Example texts
    texts = [
        "I absolutely love this product! It's amazing and exceeded all my expectations.",
        "This is the worst experience I've ever had. Completely disappointed.",
        "It's okay, nothing special but not terrible either.",
        "The weather today is nice, and I'm feeling great!"
    ]
    
    print("\n" + "="*70)
    print("SENTIMENT ANALYSIS RESULTS")
    print("="*70)
    
    for i, text in enumerate(texts, 1):
        print(f"\nText {i}: {text}")
        print("-" * 70)
        
        results = analyzer.analyze(text)
        
        for method, result in results.items():
            if method == 'consensus':
                print(f"\n{'CONSENSUS':>15}: {result['sentiment']}")
                print(f"{'Confidence':>15}: {result['confidence']:.2f}")
                print(f"{'Agreement':>15}: {result['agreement']:.2%}")
            else:
                print(f"\n{result['method']:>15}: {result['sentiment']}")
                if 'scores' in result:
                    print(f"{'Scores':>15}: {result['scores']}")
                if 'polarity' in result:
                    print(f"{'Polarity':>15}: {result['polarity']:.3f}")
                    print(f"{'Subjectivity':>15}: {result['subjectivity']:.3f}")
                if 'confidence' in result:
                    print(f"{'Confidence':>15}: {result['confidence']:.3f}")


if __name__ == "__main__":
    main()
