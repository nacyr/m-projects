# Knowledge base about Engr. Muazu Jaji Sambo
candidate_info = {
    "name": "Engr. Muazu Jaji Sambo",
    "date_of_birth": "Information not publicly available in detail, but he has been active in politics since 1998.",
    "place_of_birth": "Information not publicly available.",
    "biography": "Engr. Muazu Jaji Sambo has a background in engineering and administration. He has served as the Honourable Minister of Transportation and also as the Minister of State for Works and Housing. His political career began in 1998. He has a history of working with President Muhammadu Buhari since 2003. He was a foundation member of the All Peoples Party (APP) in Taraba State and was closely associated with the late Governor Danbaba Suntai. He also aspired for the Taraba State Governorship seat in 1999.",
    "political_experience": [
        "Served as Honourable Minister of Transportation.",
        "Served as Minister of State for Works and Housing.",
        "Contested for Taraba State Governorship in 1999.",
        "Foundation member of the All Peoples Party (APP) in Taraba State.",
        "Worked with President Muhammadu Buhari since 2003.",
        "Served as Taraba State Collation Centre Agent for General Muhammadu Buhari (Rtd) during the 2003 Presidential election."
    ],
    "taraba_state_connection": "He has a long-standing political involvement in Taraba State, dating back to 1998. He was a foundation member of the APP in Taraba and was associated with the late Governor Danbaba Suntai. He also aspired for the governorship in 1999. His ministerial tenures are seen as preparation for leading Taraba, with efforts made to attract development and create jobs in the state.",
    "ministerial_contributions": {
        "transportation": "As Minister of Transportation, he advocated for passenger safety, notably concerning the Abuja-Kaduna train incident, prioritizing the families of abducted passengers. He is credited with initiating visible projects and facilitating employment opportunities.",
        "works_housing": "During his tenure as Minister of State for Works and Housing, he contributed to the housing and infrastructure sectors, undertaking notable projects and reforms."
    },
    "vision_for_taraba": "His campaign for governor emphasizes his experience, deep roots in Taraba, and past contributions as evidence of his suitability for leadership. The narrative positions him as a proven leader ready to bring development and address the state's challenges.",
    "qualities": "Described as a man of integrity, humility, and compassion, who prioritizes service over personal gain."
}

def get_candidate_info(query):
    """
    Responds to user queries about Engr. Muazu Jaji Sambo.
    """
    query = query.lower()
    response = "I'm sorry, I don't have specific information on that aspect. Please try asking about his biography, political experience, connection to Taraba State, ministerial contributions, vision, or qualities."

    if "date of birth" in query or "dob" in query:
        response = f"Date of Birth: {candidate_info['date_of_birth']}"
    elif "place of birth" in query or "born" in query:
        response = f"Place of Birth: {candidate_info['place_of_birth']}"
    elif "biography" in query or "tell me about him" in query or "who is he" in query:
        response = candidate_info["biography"]
    elif "political experience" in query or "political career" in query:
        response = "Here is information about his political experience:\n" + "\n".join([f"- {exp}" for exp in candidate_info["political_experience"]])
    elif "taraba state" in query or "connection to taraba" in query:
        response = candidate_info["taraba_state_connection"]
    elif "transportation" in query and "minister" in query:
        response = candidate_info["ministerial_contributions"]["transportation"]
    elif "works and housing" in query and "minister" in query:
        response = candidate_info["ministerial_contributions"]["works_housing"]
    elif "ministerial contributions" in query or "contributions as minister" in query:
        response = f"Ministerial Contributions:\nTransportation: {candidate_info['ministerial_contributions']['transportation']}\nWorks and Housing: {candidate_info['ministerial_contributions']['works_housing']}"
    elif "vision" in query or "plans for taraba" in query or "governorship vision" in query:
        response = candidate_info["vision_for_taraba"]
    elif "qualities" in query or "characteristics" in query or "personality" in query:
        response = candidate_info["qualities"]
    elif "name" in query:
        response = f"The candidate's name is {candidate_info['name']}."

    return response

# Main loop for the AI assistant
if __name__ == "__main__":
    print("Hello! I am an AI assistant providing information about Engr. Muazu Jaji Sambo.")
    print("You can ask me about his name, date of birth, place of birth, biography, political experience, connection to Taraba State, ministerial contributions, vision for Taraba, or his qualities.")
    print("Type 'quit' to exit.")

    while True:
        user_query = input("You: ")
        if user_query.lower() == 'quit':
            print("AI Assistant: Goodbye!")
            break
        else:
            ai_response = get_candidate_info(user_query)
            print(f"AI Assistant: {ai_response}")