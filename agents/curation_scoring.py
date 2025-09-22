import json

def curation_scoring_agent(memo):
    """
    Applies weightages to memo parameters and generates a curation scorecard.
    Flags if company should proceed to next stage.
    """

    # Example weights (you can tune later)
    weights = {
        "founder_fit": 0.25,
        "market_size": 0.2,
        "problem_strength": 0.2,
        "differentiation": 0.15,
        "team_traction": 0.2
    }

    # Example scoring logic
    scorecard = {
        "founder_fit": 0.8,
        "market_size": 0.7,
        "problem_strength": 0.75,
        "differentiation": 0.6,
        "team_traction": 0.7
    }

    total_score = sum(scorecard[param] * weights[param] for param in weights)

    scorecard["total_score"] = round(total_score, 2)
    scorecard["proceed_to_next_stage"] = total_score >= 0.7  # Threshold example

    # Save scorecard locally
    with open("outputs/scorecard.json", "w") as f:
        json.dump(scorecard, f, indent=4)

    return scorecard
