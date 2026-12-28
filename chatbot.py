# Task 4: College and Hostel Admission Enquiry Bot (rule-based)
# All college details below are SAMPLE data. Replace them with real ones.

MENU = "Type a number or topic: 1. Courses, 2. Eligibility, 3. Admission fees, 4. Documents, 5. How to apply, 6. Hostel facilities, 7. Hostel fees, 8. Contact"


def clean_text(text):
    """Lowercase the input and remove extra spaces and end punctuation."""
    return text.lower().strip().rstrip("!?. ")


def get_reply(message):
    """Return the bot's reply for a cleaned message."""
    if message in ("hello", "hi", "hey", "menu", "help"):
        return MENU
    elif message in ("1", "courses"):
        return "Courses (sample): B.Tech, BCA, BBA and B.Com."
    elif message in ("2", "eligibility"):
        return "Eligibility (sample): 12th pass with at least 50% marks. B.Tech also needs maths."
    elif message in ("3", "admission fees"):
        return "Yearly fees (sample): B.Tech Rs 90,000, BCA Rs 50,000, BBA Rs 45,000, B.Com Rs 30,000."
    elif message in ("4", "documents"):
        return "Documents (sample): 10th and 12th marksheets, leaving certificate, ID proof and photos."
    elif message in ("5", "apply"):
        return "How to apply (sample): fill in the online form, upload documents and pay the form fee."
    elif message in ("6", "hostel"):
        return "Hostel (sample): separate boys' and girls' hostels with Wi-Fi, mess and study room."
    elif message in ("7", "hostel fees"):
        return "Hostel fees (sample): Rs 60,000 per year including mess."
    elif message in ("8", "contact"):
        return "Office (sample): admissions@example.com, Monday to Saturday, 10 AM to 5 PM."
    elif message in ("thanks", "thank you"):
        return "You're welcome!"
    elif message in ("bye", "goodbye"):
        return "Goodbye! All the best for your admission."
    else:
        return "Sorry, I don't understand. Type 'menu' to see the options."


def main():
    print("Bot: Welcome to the admission helpdesk!")
    print("Bot:", MENU)

    while True:
        message = clean_text(input("You: "))
        print("Bot:", get_reply(message))

        if message in ("bye", "goodbye"):
            break


if __name__ == "__main__":
    main()
