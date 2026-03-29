# ==============================
# AI Assistant for Engr. Muazu Jaji Sambo
# ==============================

# ------------------------------
# 📚 LOCAL KNOWLEDGE BASE
# ------------------------------
candidate_info = {
    "name": "Engr. Muazu Jaji Sambo",
    "date_of_birth": "Not publicly available",
    "place_of_birth": "Not publicly available",
    "biography": (
        "Engr. Muazu Jaji Sambo is a Nigerian engineer and administrator. "
        "He has served as Minister of Transportation and Minister of State for Works and Housing."
    ),
    "political_experience": [
        "Minister of Transportation",
        "Minister of State for Works and Housing",
        "Governorship aspirant in Taraba State (1999)",
        "Foundation member of APP in Taraba State",
        "Worked with Muhammadu Buhari since 2003"
    ],
    "taraba": "He has long-standing political involvement in Taraba State.",
    "vision": "Focused on development, job creation, and infrastructure.",
    "qualities": "Integrity, humility, and commitment to service."
}

# ------------------------------
# 🧠 INTELLIGENT RESPONSE SYSTEM
# ------------------------------
def get_candidate_info(query):
    query_lower = query.lower()

    # Keyword groups
    position_keywords = ["position", "positions", "role", "roles", "office", "served", "hold"]
    bio_keywords = ["who is", "tell me about", "biography"]
    age_keywords = ["age", "how old"]
    birth_keywords = ["born", "birth"]
    vision_keywords = ["vision", "plan", "goal"]
    quality_keywords = ["quality", "character", "personality"]

    # ------------------------------
    # ✅ LOCAL RESPONSES
    # ------------------------------
    if "name" in query_lower:
        return candidate_info["name"]

    elif any(word in query_lower for word in age_keywords):
        return "His exact age is not publicly available."

    elif any(word in query_lower for word in birth_keywords):
        return candidate_info["place_of_birth"]

    elif any(word in query_lower for word in bio_keywords):
        return candidate_info["biography"]

    elif any(word in query_lower for word in position_keywords):
        return "He has held the following positions:\n" + "\n".join(
            f"- {exp}" for exp in candidate_info["political_experience"]
        )

    elif "taraba" in query_lower:
        return candidate_info["taraba"]

    elif any(word in query_lower for word in vision_keywords):
        return candidate_info["vision"]

    elif any(word in query_lower for word in quality_keywords):
        return candidate_info["qualities"]

    # ------------------------------
    # 🔥 GENERAL QUESTIONS
    # ------------------------------
    elif "how is" in query_lower:
        return (
            "Engr. Muazu Jaji Sambo is a Nigerian engineer and experienced public servant "
            "who has contributed in transportation and infrastructure development."
        )

    # ------------------------------
    # 🤖 DEFAULT RESPONSE
    # ------------------------------
    else:
        return (
            "I'm not sure I understand your question. "
            "Try asking about his biography, roles, vision, or background."
        )

# ------------------------------
# 🚀 MAIN PROGRAM LOOP
# ------------------------------
def main():
    print("Hello! I am an AI assistant about Engr. Muazu Jaji Sambo.")
    print("Ask me anything. Type 'quit' to exit.\n")

    while True:
        user_query = input("You: ")

        if user_query.lower() == "quit":
            print("AI Assistant: Goodbye!")
            break

        response = get_candidate_info(user_query)
        print("AI Assistant:", response)

# ------------------------------
# Run the assistant
# ------------------------------
if __name__ == "__main__":
    main()