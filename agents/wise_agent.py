import json

def wise_agent_generate_questions(memo):
    """
    Generate a list of founder-specific questions based on the memo.
    """
    questions = []

    # Example: check key memo fields
    if "founder_profile" in memo:
        questions.append(f"Can you elaborate on your background and previous experience, {memo['founder_profile'].get('name', '')}?")
    
    if "problem_market" in memo:
        questions.append(f"What makes your solution unique in this market?")
        questions.append(f"How big is the market opportunity for this problem?")

    if "competition" in memo:
        questions.append("Who are your main competitors and how do you differentiate from them?")

    if "team_traction" in memo:
        questions.append("Can you describe the team strengths and traction so far?")

    # Always add a generic closing question
    questions.append("Any additional info you'd like to share about your startup?")

    return questions


def wise_agent_update_memo(memo, responses):
    """
    Update the memo based on founder's responses.
    """
    updated_memo = memo.copy()

    # Example: store responses under "interview_responses"
    updated_memo["interview_responses"] = responses

    # Optionally refine certain fields
    if "founder_profile" in updated_memo and "name" in updated_memo["founder_profile"]:
        updated_memo["founder_profile"]["additional_notes"] = responses.get("founder_profile", "")

    return updated_memo
