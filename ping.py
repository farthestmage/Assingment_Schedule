def send_email(user):
    print(f"📧 Email sent to {user['email']}")

def send_sms(user):
    print(f"📱 SMS sent to {user['phone']}")

def send_whatsapp(user):
    print(f"💬 WhatsApp sent to {user['phone']}")

def make_call(user):
    print(f"📞 Call placed to {user['phone']}")
