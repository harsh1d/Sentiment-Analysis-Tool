"""
Example Usage of Sentiment Analysis Tool
This script demonstrates various ways to use the sentiment analyzer
"""

from sentiment_analyzer import SentimentAnalyzer


def basic_example():
    """Basic sentiment analysis example"""
    print("=" * 70)
    print("BASIC EXAMPLE")
    print("=" * 70)
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    # Analyze a single text
    text = "I really love this new phone! It's absolutely fantastic!"
    results = analyzer.analyze(text)
    
    print(f"\nText: {text}")
    print(f"VADER Sentiment: {results['vader']['sentiment']}")
    print(f"TextBlob Sentiment: {results['textblob']['sentiment']}")
    print(f"Consensus: {results['consensus']['sentiment']}")


def detailed_example():
    """Detailed sentiment analysis with all scores"""
    print("\n" + "=" * 70)
    print("DETAILED EXAMPLE")
    print("=" * 70)
    
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    text = "This product is okay, but I expected better quality for the price."
    results = analyzer.analyze(text)
    
    print(f"\nText: {text}\n")
    
    # VADER results
    print("VADER Analysis:")
    print(f"  Sentiment: {results['vader']['sentiment']}")
    print(f"  Compound Score: {results['vader']['scores']['compound']:.3f}")
    print(f"  Positive: {results['vader']['scores']['pos']:.3f}")
    print(f"  Neutral: {results['vader']['scores']['neu']:.3f}")
    print(f"  Negative: {results['vader']['scores']['neg']:.3f}")
    
    # TextBlob results
    print("\nTextBlob Analysis:")
    print(f"  Sentiment: {results['textblob']['sentiment']}")
    print(f"  Polarity: {results['textblob']['polarity']:.3f}")
    print(f"  Subjectivity: {results['textblob']['subjectivity']:.3f}")
    
    # Consensus
    print("\nConsensus:")
    print(f"  Sentiment: {results['consensus']['sentiment']}")
    print(f"  Confidence: {results['consensus']['confidence']:.2%}")
    print(f"  Agreement: {results['consensus']['agreement']:.2%}")


def batch_example():
    """Batch processing example"""
    print("\n" + "=" * 70)
    print("BATCH PROCESSING EXAMPLE")
    print("=" * 70)
    
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    # Multiple texts
    texts = [
        "The customer service was excellent and very helpful!",
        "I'm extremely disappointed with this purchase.",
        "It's a decent product, nothing extraordinary.",
        "Best purchase I've made all year! Highly recommend!",
        "Worst experience ever. Complete waste of money."
    ]
    
    # Analyze all texts
    results_list = analyzer.analyze_batch(texts)
    
    print("\nAnalyzing multiple customer reviews:\n")
    
    for i, (text, results) in enumerate(zip(texts, results_list), 1):
        sentiment = results['consensus']['sentiment']
        confidence = results['consensus']['confidence']
        
        print(f"{i}. \"{text}\"")
        print(f"   → {sentiment} (Confidence: {confidence:.2%})\n")


def single_method_example():
    """Example using a single analysis method"""
    print("\n" + "=" * 70)
    print("SINGLE METHOD EXAMPLE")
    print("=" * 70)
    
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    text = "This movie was absolutely terrible and boring."
    
    # Analyze with only VADER
    print("\nUsing only VADER:")
    results = analyzer.analyze(text, methods='vader')
    print(f"Text: {text}")
    print(f"Sentiment: {results['vader']['sentiment']}")
    print(f"Scores: {results['vader']['scores']}")
    
    # Analyze with only TextBlob
    print("\nUsing only TextBlob:")
    results = analyzer.analyze(text, methods='textblob')
    print(f"Sentiment: {results['textblob']['sentiment']}")
    print(f"Polarity: {results['textblob']['polarity']:.3f}")


def real_world_example():
    """Real-world application example: Product review analysis"""
    print("\n" + "=" * 70)
    print("REAL-WORLD EXAMPLE: Product Review Analysis")
    print("=" * 70)
    
    analyzer = SentimentAnalyzer(use_transformer=False)
    
    # Simulated product reviews
    reviews = {
        "Review 1": "This laptop is amazing! Fast, reliable, and great battery life.",
        "Review 2": "Terrible build quality. Broke after just 2 weeks.",
        "Review 3": "It's okay for basic tasks, but nothing special.",
        "Review 4": "Exceeded my expectations! Best laptop I've owned.",
        "Review 5": "Poor customer support and the product arrived damaged."
    }
    
    print("\nAnalyzing product reviews...\n")
    
    positive_count = 0
    negative_count = 0
    neutral_count = 0
    
    for review_id, review_text in reviews.items():
        results = analyzer.analyze(review_text)
        sentiment = results['consensus']['sentiment']
        
        # Count sentiments
        if sentiment == 'Positive':
            positive_count += 1
        elif sentiment == 'Negative':
            negative_count += 1
        else:
            neutral_count += 1
        
        print(f"{review_id}: {sentiment}")
        print(f"  \"{review_text}\"")
        print()
    
    # Summary
    total = len(reviews)
    print("-" * 70)
    print("SUMMARY:")
    print(f"  Positive Reviews: {positive_count} ({positive_count/total:.1%})")
    print(f"  Negative Reviews: {negative_count} ({negative_count/total:.1%})")
    print(f"  Neutral Reviews: {neutral_count} ({neutral_count/total:.1%})")
    print(f"  Overall Rating: ", end="")
    
    if positive_count > negative_count:
        print("👍 Mostly Positive")
    elif negative_count > positive_count:
        print("👎 Mostly Negative")
    else:
        print("😐 Mixed Reviews")


def main():
    """Run all examples"""
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + "  SENTIMENT ANALYSIS TOOL - EXAMPLES  ".center(68) + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    
    # Run examples
    basic_example()
    detailed_example()
    batch_example()
    single_method_example()
    real_world_example()
    
    print("\n" + "=" * 70)
    print("Examples completed! Try modifying the texts to see different results.")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
