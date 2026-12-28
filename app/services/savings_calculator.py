def calculate_savings(original,optimized):
    tokens_saved=(
        original['estimated_tokens']
        - optimized['estimated_tokens']
    )
    original_tokens=original['estimated_tokens']
    if original_tokens >0:
        savings_percentage=(tokens_saved/original_tokens)*100
    else:
        savings_percentage=0
    return {
        "tokens_saved":tokens_saved,
        "savings_percentage":round(savings_percentage,2)

    }