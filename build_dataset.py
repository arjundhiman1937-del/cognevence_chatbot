"""Writes data/intents.json and data/test_queries.csv (hand-written data for a fictional institute)."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent

# tag: (patterns separated by "|", responses separated by "|")
INTENTS = {
    "greeting": (
        "hi|hello|hey|hey there|good morning|good evening|hello bot|hi there|namaste|good afternoon|hey buddy|is anyone there",
        "Hello! I'm the LearnHub assistant. Ask me about courses, fees, admissions or certificates.|Hi there! How can I help you today?"),
    "goodbye": (
        "bye|goodbye|see you|see you later|talk to you later|exit|quit|i am leaving|good night|catch you later|bye for now|that is all bye",
        "Goodbye! Good luck with your learning.|See you soon!"),
    "thanks": (
        "thanks|thank you|thanks a lot|thank you so much|that was helpful|great help|much appreciated|thanks for the info|ok thanks|awesome thank you|you helped me a lot|nice thanks",
        "You're welcome!|Happy to help. Anything else?"),
    "bot_identity": (
        "who are you|what are you|are you a bot|are you human|what is your name|tell me about yourself|am i talking to a person|are you a real person|who am i chatting with|introduce yourself|are you a robot|your name please",
        "I'm the LearnHub assistant, a chatbot built with NLP. I'm not a human."),
    "courses": (
        "what courses do you offer|list of courses|which programs are available|what can i learn here|show me your courses|do you teach python|is there a machine learning course|available courses|what subjects do you teach|i want to study data science|course catalogue|do you have an ai course",
        "We offer Python Programming, Data Science, Machine Learning, and Web Development."),
    "fees": (
        "what is the fee|how much does the course cost|course price|fee structure|how much do i have to pay|tuition charges|is the python course expensive|cost of machine learning course|tell me the fees|what are your charges|price of the program|how much money is required",
        "Sample fees: Python Rs 8,000, Web Development Rs 12,000, Data Science Rs 18,000, Machine Learning Rs 20,000."),
    "payment": (
        "how can i pay|payment methods|do you accept upi|can i pay by card|is emi available|can i pay in installments|online payment options|can i pay in cash|do you take net banking|how to make the payment|split the fee into parts|monthly payment plan",
        "You can pay by UPI, card or net banking. Courses above Rs 10,000 can be paid in 3 installments."),
    "admission": (
        "how to enroll|how can i join|admission process|i want to register|how do i sign up for a course|enrollment steps|how to apply|i want to take admission|registration procedure|can i join now|where is the application form|steps to get admitted",
        "To enroll: 1) choose a course, 2) fill the online form, 3) pay the fee. You get login details by email."),
    "eligibility": (
        "who can join|what is the eligibility|do i need programming experience|is this course for beginners|can a non it student apply|minimum qualification required|i have never coded before|do i need a degree|can diploma holders join|prerequisites for the course|is there an age limit|do i need to know maths",
        "Beginners are welcome for Python and Web Development. Data Science and Machine Learning need basic Python."),
    "duration": (
        "how long is the course|course duration|how many months|how many weeks does it take|length of the program|when will i finish|duration of python training|is it a short term course|how much time to complete|how many hours per week|time required to finish|months needed for machine learning",
        "Python takes 6 weeks, Web Development 12 weeks, Data Science and Machine Learning 16 weeks each (about 8 hours a week)."),
    "schedule": (
        "class timings|when are the classes|batch timing|are there weekend batches|do you have evening classes|what time does the class start|next batch date|when does the new batch begin|class schedule|can i attend on sunday|morning batch available|timetable",
        "New batches start on the 1st of each month. Choose weekdays 7-9 PM or weekends 10 AM-2 PM."),
    "mode": (
        "are classes online or offline|is it online|do you have a physical campus|can i study from home|are lectures recorded|what if i miss a class|live or recorded classes|can i watch the videos later|distance learning option|classroom training available|is it remote|how are classes conducted",
        "Classes are live online and every session is recorded, so you can watch it later."),
    "certificate": (
        "do you give a certificate|will i get certified|certificate after completion|is the certificate valid|when will i receive my certificate|certification details|do i get proof of completion|how to download certificate|is there a final exam for certificate|course completion certificate|can i add the certificate to linkedin|certificate criteria",
        "You get a certificate after finishing 75% of sessions and the final project. It is downloadable from your dashboard."),
    "placement": (
        "do you provide placement|job assistance|will i get a job|is there internship support|placement record|career support|help with interviews|resume review available|do companies hire from here|job guarantee|internship opportunities|can you help me find work",
        "We offer resume reviews, mock interviews and internship leads. We do not guarantee a job."),
    "refund": (
        "can i get a refund|refund policy|i want my money back|how to cancel my enrollment|cancel my admission|what if i do not like the course|is the fee refundable|money return rules|i want to withdraw|drop the course and get refund|cancellation charges|refund process",
        "Full refund within 7 days of batch start, if you attended no more than 2 sessions. Email support to request it."),
    "scholarship": (
        "do you offer scholarships|any discount available|is there a student discount|offers on fees|can i get a fee concession|financial aid|coupon code|reduce the price for me|early bird offer|group discount for friends|merit scholarship|any deal going on",
        "Students get 10% off with a valid ID. Groups of 3 or more get 15% off. Discounts cannot be combined."),
    "contact": (
        "how can i contact you|support email|phone number|i want to talk to a human|connect me to an agent|customer care|where can i send my complaint|helpline|how to reach the team|speak with a counsellor|contact details|email address of support",
        "Email support@learnhub.example. The team replies within one working day."),
    "out_of_scope": (
        "how is the weather|will it rain tomorrow|tell me a joke|play some music|what is the time now|who is the prime minister|latest news today|score of the football game|book a flight ticket|i am hungry|recommend a movie|what is two plus two|translate this into hindi|set an alarm|where is the nearest restaurant|how do i cook rice|price of gold today|what is the population of india|tell me a story|which phone should i buy|do you like me|turn off the lights",
        "Sorry, that is outside what I can help with. Ask me about courses, fees, admission or certificates."),
}

# Phrasings that are NOT in the training patterns. "fallback" = the bot should admit it does not know.
TEST_QUERIES = [
    ("hello there bot", "greeting"), ("hey good morning", "greeting"),
    ("ok bye then", "goodbye"), ("i will see you tomorrow", "goodbye"),
    ("thanks so much for your help", "thanks"), ("that helped, cheers", "thanks"),
    ("are you an actual human", "bot_identity"), ("may i know your name", "bot_identity"),
    ("which courses can i take", "courses"), ("do you have web development training", "courses"),
    ("how much is the data science course", "fees"), ("what will it cost me", "fees"),
    ("is upi payment accepted", "payment"), ("can i pay the amount in emi", "payment"),
    ("how do i register myself", "admission"), ("what is the procedure to enrol", "admission"),
    ("i am a complete beginner can i join", "eligibility"), ("is coding knowledge necessary", "eligibility"),
    ("how many weeks is the python course", "duration"), ("how long will it take to complete", "duration"),
    ("do you run classes on weekends", "schedule"), ("when is the next batch starting", "schedule"),
    ("will the lectures be online", "mode"), ("i missed a lecture, is there a recording", "mode"),
    ("will i receive any certification", "certificate"), ("is a certificate provided at the end", "certificate"),
    ("do you help students get jobs", "placement"), ("is internship assistance provided", "placement"),
    ("how do i get my money refunded", "refund"), ("i want to cancel and get my fees back", "refund"),
    ("any concession for students", "scholarship"), ("is there a discount code", "scholarship"),
    ("give me your helpline number", "contact"), ("i need to speak to a real agent", "contact"),
    ("what is the weather today", "fallback"), ("who won the cricket match", "fallback"),
    ("order me a pizza", "fallback"), ("asdfgh qwerty", "fallback"),
    ("sing a song for me", "fallback"), ("what is the capital of france", "fallback"),
]
# Second set, written after the model was tuned and scored once: the honest number.
FINAL_QUERIES = [
    ("hiya", "greeting"), ("see you next week", "goodbye"), ("thank you very much for the details", "thanks"),
    ("is this a bot i am talking to", "bot_identity"), ("name the programs you teach", "courses"),
    ("what are the charges for web development", "fees"), ("can i pay with a debit card", "payment"),
    ("how can i sign up", "admission"), ("can a commerce student learn this", "eligibility"),
    ("what is the length of the data science program", "duration"), ("are evening batches available", "schedule"),
    ("is there any offline centre", "mode"), ("do i get a certificate when i finish", "certificate"),
    ("will you help me with job interviews", "placement"), ("what is your cancellation and refund rule", "refund"),
    ("can you give me some discount", "scholarship"), ("how do i reach your support team", "contact"),
    ("who painted the mona lisa", "fallback"), ("can you fix my laptop", "fallback"),
    ("what is bitcoin worth", "fallback"), ("suggest a good recipe for dinner", "fallback"),
    ("how tall is mount everest", "fallback"), ("call my mother", "fallback"), ("zzzz blorp", "fallback"),
]

if __name__ == "__main__":
    data = {"intents": [{"tag": t, "patterns": p.split("|"), "responses": r.split("|")}
                        for t, (p, r) in INTENTS.items()]}
    (HERE / "intents.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    with (HERE / "test_queries.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["query", "expected"])
        w.writerows(TEST_QUERIES)
    with (HERE / "final_queries.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["query", "expected"])
        w.writerows(FINAL_QUERIES)
    print(len(data["intents"]), "intents,", sum(len(i["patterns"]) for i in data["intents"]), "patterns")
