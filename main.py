import os
from datetime import datetime, date
from twilio.rest import Client

# Secrets theke nebe
SID = os.environ.get("TWILIO_SID")
TOKEN = os.environ.get("TWILIO_TOKEN")
FROM_NUM = os.environ.get("TWILIO_NUMBER")
TO_NUM = os.environ.get("MY_NUMBER")

EXAM_DATE = date(2027, 2, 15)
today = date.today()
remain = (EXAM_DATE - today).days

# Ekhon Dhaka time e koi ta baje
now = datetime.now()
hour = now.hour
weekday = today.weekday() # Mon=0, Tue=1, Wed=2, Thu=3, Fri=4, Sat=5, Sun=6

message = ""
call_text = ""

# Schedule logic
if weekday in [0, 2, 3]: # Mon, Wed, Thu
    if hour < 12:
        greeting = "Ohayou gozaimasu! ☀️"
        task = "Ekhon Kanji time! 7-9 ta porjonto Kanji poro."
    else:
        greeting = "Konbanwa! 🌙"
        task = "Ekhon Irodori + Irodori Revise + Speaking Practice! 7ta theke suru koro."
elif weekday in [4, 5, 6]: # Fri, Sat, Sun
    if hour < 12:
        greeting = "Ohayou gozaimasu! ☀️"
        task = "Ekhon Irodori + Irodori Revise + Speaking Practice! Sokal 7ta theke Dupur 1ta porjonto."
    else:
        greeting = "Konbanwa! 🌙"
        task = "Ekhon Kanji time! Rat 11ta theke Kanji poro."
else: # Tuesday - rest
    greeting = "Ohayou gozaimasu! ☀️"
    task = "Aj Tuesday, halka revise koro."

full_msg = f"{greeting}\n{task}\n\nGanbatte Kudasai! 💪🇯🇵\nExam: Feb 15, 2027\nAr matro {remain} din baki!"

print(full_msg)

# Twilio diye Call + SMS
if SID and TOKEN and FROM_NUM and TO_NUM:
    client = Client(SID, TOKEN)
    # 1. SMS
    client.messages.create(body=full_msg, from_=FROM_NUM, to=TO_NUM)
    print("SMS sent")
    # 2. Call - call e bolbe
    client.calls.create(
        twiml=f'<Response><Say language="en-US">{greeting} {task} Ganbatte Kudasai! Exam in {remain} days.</Say></Response>',
        from_=FROM_NUM,
        to=TO_NUM
    )
    print("Call sent")
else:
    print("Secrets missing!")
