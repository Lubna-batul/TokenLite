from services.text_processor import read_text
from services.token_counter import count_token
from services.text_optimizer import optimize_text
from services.savings_calculator import calculate_savings
user_text= input("enter text: ")

cleaned_text=read_text(user_text)
if cleaned_text:


    original=count_token(cleaned_text)
    optimized_text=optimize_text(cleaned_text)
    optimized=count_token(optimized_text)
    savings_token=calculate_savings(original,optimized)
    
    print("\n ---TokenLite Results---")

    print("\nOriginal Tokens:", original["estimated_tokens"])
    print("Optimized Tokens:", optimized["estimated_tokens"])

    print("\nOriginal Characters:", original["characters"])
    print("Optimized Characters:", optimized["characters"])
    print("\nTokens Saved:", savings_token["tokens_saved"])

    print("\n saving percentage:", savings_token['savings_percentage'],"%")
    print("\nOptimized Text:")
    print(optimized_text) 
else:
    print("Please enter some valid text")