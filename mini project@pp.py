from textblob import TextBlob

# Interview Questions

questions = [
    "Tell me about yourself",
    "What are your strengths?",
    "Why should we hire you?",
    "What are your weaknesses?"
]

# Keywords for accuracy check

keywords = ["experience", "skills", "team", "project", "hardworking", "leader"]

# Confidence Analysis

def analyze_confidence(answer):
    length = len(answer.split())
    
    if length > 20:
        return "High Confidence", 3
    elif length > 10:
        return "Moderate Confidence", 2
    else:
        return "Low Confidence", 1

# Accuracy Check (Keyword Matching)

def check_accuracy(answer):
    score = 0
    for word in keywords:
        if word in answer.lower():
            score += 1
    return score

# Sentiment Analysis

def analyze_sentiment(answer):
    polarity = TextBlob(answer).sentiment.polarity
    
    if polarity > 0:
        return "Positive Tone", 2
    elif polarity == 0:
        return "Neutral Tone", 1
    else:
        return "Negative Tone", 0

# Feedback Generator

def generate_feedback(confidence, acc_score, sentiment, total_score):
    print("\n--- Feedback ---")
    print("Confidence Level:", confidence)
    print("Keyword Score:", acc_score)
    print("Tone:", sentiment)
    
    print("\nOverall Score:", total_score, "/10")
    
    if total_score >= 8:
        print("Excellent answer!")
    elif total_score >= 5:
        print("Good, but can improve ")
    else:
        print("Needs improvement Try to be more detailed and confident.")

# Main Program

def run_interview():
    print("=== AI Interview Simulator ===\n")
    
    total_final_score = 0
    
    for q in questions:
        print("\nQuestion:", q)
        answer = input("Your Answer: ")
        
        # Analysis
        confidence, conf_score = analyze_confidence(answer)
        acc_score = check_accuracy(answer)
        sentiment, sent_score = analyze_sentiment(answer)
        
        # Total Score (out of 10)
        total_score = conf_score + acc_score + sent_score
        
        # Limit score to 10
        if total_score > 10:
            total_score = 10
        
        total_final_score += total_score
        
        # Feedback
        generate_feedback(confidence, acc_score, sentiment, total_score)
    
    print("\n==============================")
    print("Final Score:", total_final_score, "/", len(questions)*10)
    
    if total_final_score > 30:
        print("Overall Performance: Excellent ")
    elif total_final_score > 20:
        print("Overall Performance: Good ")
    else:
        print("Overall Performance: Needs Improvement ")

# Run Program

if __name__ == "__main__":
    run_interview()
