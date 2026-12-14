import datetime
import os
from twilio.rest import Client

TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_TOKEN = os.environ.get("TWILIO_TOKEN")
TWILIO_NUMBER = "+17372508034"
MY_PHONE = "+8801923068868"
NAME_KATAKANA = "コウシク"

EXAM_DATE = datetime.date(2027, 2, 15)

def get_task_now():
    now_utc = datetime.datetime.utcnow() + datetime.timedelta(hours=6)
    weekday = now_utc.weekday()
    hour = now_utc.hour
    if weekday in [0, 2, 3]:
        if hour == 7:
            return ("Ohayou Gozaimasu!", "Sokal 7-9 ta: KANJI porar somoy! Kanji likhe likhe mukhosto koro.")
        if hour == 19:
            return ("Konbanwa!", "Rat 7 ta: IRODORI + Irodori Revise + Speaking Practice er somoy!")
    if weekday in [4, 5, 6]:
        if hour == 7:
            return ("Ohayou Gozaimasu!", "Sokal 7 ta - Dupur 1 ta: IRODORI + Irodori Revise + Speaking Practice! Lomba session, suru koro.")
        if hour == 23:
            return ("Konbanwa!", "Rat 11 ta: KANJI porar somoy! Ghumanor age Kanji revise koro.")
    return None

def send_all():
    result = get_task_now()
    if not result:
        print("Ekhon study time na")
        return
    greeting, task = result
    today = datetime.date.today()
    days_left = (EXAM_DATE - today).days
    full_msg = f"{greeting} {NAME_KATAKANA}-san!\n\nJapanese Study Time!\n\n{task}\n\nExam: Feb 15, 2027\nExam er ar {days_left} din baki!\n\nGanbatte Kudasai!"
    japanese_part = f"{greeting} {NAME_KATAKANA} san, Ganbatte Kudasai!"
    bangla_part = f"Porar somoy hoyeche! {task} Exam er ar {days_left} din baki."
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        client.messages.create(body=full_msg, from_=TWILIO_NUMBER, to=MY_PHONE)
        print("SMS Done")
        twiml = f'<Response><Say language="ja-JP">{japanese_part}</Say><Say language="bn-IN">{bangla_part}</Say></Response>'
        client.calls.create(twiml=twiml, to=MY_PHONE, from_=TWILIO_NUMBER)
        print("Call Done")
    except Exception as e:
        print("Twilio Fail:", e)

if __name__ == "__main__":
    send_all()
