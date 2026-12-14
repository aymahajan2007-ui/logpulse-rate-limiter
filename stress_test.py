import urllib.request
import urllib.error
import time

TARGET_URL = "http://localhost:8001/api/data"
TOTAL_ATTACKS = 15

print(f"🚀 Starting Automated Traffic Test on {TARGET_URL}...\n")

allowed = 0
blocked = 0

for i in range(1, TOTAL_ATTACKS + 1):
    try:
        # सर्वर को GET रिक्वेस्ट भेजना
        response = urllib.request.urlopen(TARGET_URL)
        status = response.getcode()
        print(f"Request #{i:02d} -> ✅ Status {status} (Allowed)")
        allowed += 1
        
    except urllib.error.HTTPError as e:
        # जब सर्वर 429 एरर फेंकता है, तो वह यहाँ पकड़ा जाता है
        print(f"Request #{i:02d} -> 🛑 Status {e.code} (BLOCKED by Rate Limiter!)")
        blocked += 1
        
    # हर रिक्वेस्ट के बीच 0.2 सेकंड का गैप (यानी 1 सेकंड में 5 रिक्वेस्ट की रफ़्तार)
    time.sleep(0.2)

print("\n--- 📊 TEST SUMMARY ---")
print(f"Total Sent : {TOTAL_ATTACKS}")
print(f"Allowed    : {allowed}")
print(f"Blocked    : {blocked}")