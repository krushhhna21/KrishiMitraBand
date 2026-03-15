import requests

def test_local_webhook():
    test_message = "Kharif fasal ke baare mein batao?"
    sender_number = "whatsapp:+919876543210"

    print(f"Submitting test message to local webhook: '{test_message}'")
    
    try:
        response = requests.post(
            "http://localhost:5000/webhook",
            data={
                "Body": test_message,
                "From": sender_number
            },
            timeout=15
        )
        
        print(f"\nStatus Code: {response.status_code}")
        print("Response Content (TwiML XML):")
        print(response.text)
        
        if "<Message>" in response.text:
            print("\n✅ Webhook generated valid Twilio XML response!")
        else:
            print("\n❌ Webhook did not return expected Twilio XML structure.")
            
    except requests.exceptions.ConnectionError:
        print("\n❌ Connection Error: Ensure `python app.py` is running in another terminal before executing this test.")

if __name__ == "__main__":
    test_local_webhook()
