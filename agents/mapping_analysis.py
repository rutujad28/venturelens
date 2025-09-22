import json

def mapping_analysis_agent(extracted_data):
    """
    Maps extracted data to evaluation parameters and creates a first draft memo.
    Returns a structured JSON dictionary.
    """

    # Example mapping logic
    memo = {
        "founder_profile": {
            "background": extracted_data.get("linkedin", "N/A"),
            "market_fit": "To be assessed"
        },
        "problem_market": {
            "problem_description": "To be extracted from pitch deck/presentation",
            "market_size": "To be estimated"
        },
        "competition_differentiators": {
            "competition": "To be analyzed",
            "differentiators": "To be analyzed"
        },
        "team_traction_financials": {
            "team": "To be summarized",
            "traction": "To be summarized",
            "financials": "To be summarized"
        }
    }

    # Save memo locally (optional)
    with open("outputs/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    return memo
