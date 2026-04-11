"""
Medium Task 1: OTP Fraud with SIM Cloning Indicators

Victim's OTP was intercepted through a compromised device.
Requires correlating phone, transaction, and device evidence.

Difficulty: Medium
- Multiple evidence sources needed
- Requires correlating device + transaction data
- 3-4 relevant tools needed
"""

task = {
    "name": "medium_otp_fraud",
    "difficulty": "medium",
    "description": "Investigate OTP interception fraud with device compromise indicators.",
    "category": "account_takeover",
    
    "initial_observation": {
        "complaint_text": (
            "Yesterday night around 11:30 PM, I received 3 OTPs on my phone that I never "
            "requested. Within minutes, Rs 1,25,000 was transferred from my savings account "
            "to three different UPI IDs. I was sleeping and only saw the SMS alerts in the "
            "morning. My phone had no unusual apps but I had connected to a free WiFi at "
            "a coffee shop two days ago. The phone was with me the entire time. I suspect "
            "someone cloned my SIM or hacked my phone remotely. My bank is ICICI and the "
            "transfers went to accounts at Paytm Payments Bank and Airtel Payments Bank."
        ),
        "complaint_category": "otp_fraud",
        "phone_number": "+91-99887-76655",
        "transaction_amount": 125000.0,
        "upi_id": "mule_acc1@paytm,mule_acc2@paytm,mule_acc3@airtel",
        "ip_address": "45.33.32.156",
        "email_address": "victim_icici@gmail.com",
        "suspect_domain": None,
        "previous_reports": 0,
        "victim_age": 34,
        "victim_location": "Bengaluru, Karnataka",
        "digital_literacy_level": "high",
        "reported_timestamp": "2026-03-20T08:15:00Z",
        "transaction_method": "UPI",
        "device_type": "Android smartphone",
    },
    
    "ground_truth": {
        "fraud_type": "otp_fraud",
        "risk_level": "critical",
        "recommended_action": "freeze_account",
        "relevant_tools": [
            "device_fingerprint", "trace_transaction",
            "ip_geolocation", "check_previous_reports"
        ],
        "red_herring_tools": ["domain_whois"],
        "min_optimal_steps": 4,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "device_fingerprint": {
            "device_id": "ANDROID-a8f3e2d1c4b5",
            "os_version": "Android 14",
            "installed_apps_suspicious": ["SMSForwarder_v2.3 (hidden)", "RemoteAccess_Pro"],
            "root_status": "not_rooted",
            "last_wifi_connected": "CoffeeShop_FreeWiFi",
            "background_processes": ["com.smsforwarder.hidden", "com.remote.access.pro"],
            "permissions_granted": ["SMS_READ", "SMS_SEND", "INTERNET", "BOOT_COMPLETED"],
            "installation_source": "sideloaded_apk",
            "verdict": "Device compromised via sideloaded SMS forwarder app - likely installed via malicious WiFi portal"
        },
        "trace_transaction": {
            "transactions": [
                {"id": "TXN001", "amount": 49999, "receiver": "mule_acc1@paytm", "time": "23:31", "bank": "Paytm Payments Bank"},
                {"id": "TXN002", "amount": 49999, "receiver": "mule_acc2@paytm", "time": "23:33", "bank": "Paytm Payments Bank"},
                {"id": "TXN003", "amount": 25002, "receiver": "mule_acc3@airtel", "time": "23:35", "bank": "Airtel Payments Bank"}
            ],
            "total": 125000,
            "pattern": "structured_below_50k",
            "all_receivers_account_age": "< 15 days",
            "verdict": "Structured transactions below Rs 50K limit to newly created mule accounts"
        },
        "ip_geolocation": {
            "ip_address": "45.33.32.156",
            "country": "Netherlands",
            "city": "Amsterdam",
            "isp": "NordVPN",
            "is_vpn": True,
            "is_datacenter": True,
            "is_tor": False,
            "threat_score": 0.85,
            "verdict": "VPN exit node in Netherlands - attacker hiding real location"
        },
        "check_previous_reports": {
            "phone_reports": 0,
            "wifi_ssid_reports": 8,
            "upi_reports": 12,
            "total_victims": 12,
            "total_amount_lost": 890000.0,
            "wifi_attack_pattern": "Evil twin WiFi at coffee shops in Bengaluru",
            "case_number": "CC/KA/2026/00156",
            "verdict": "Linked to WiFi-based attack campaign targeting Bengaluru coffee shops"
        },
        "lookup_phone_reputation": {
            "phone_number": "+91-99887-76655",
            "carrier": "Airtel",
            "type": "mobile",
            "spam_reports": 0,
            "risk_score": 0.1,
            "verdict": "Victim's own phone - no spam history"
        },
        "domain_whois": {
            "domain": "N/A",
            "verdict": "No domain involved in this case - not relevant"
        },
    },
    
    "evidence_chains": {
        "device_fingerprint": ["SMS forwarder app found", "Sideloaded via malicious WiFi"],
        "trace_transaction": ["Structured below Rs 50K", "Mule accounts < 15 days old"],
        "ip_geolocation": ["VPN from Netherlands", "Attacker hiding location"],
        "check_previous_reports": ["8 WiFi attack reports at Bengaluru cafes"],
    },
    
    "contradictions": {},
    
    "initial_leads": [
        "3 unrequested OTPs received at 11:30 PM",
        "Rs 1.25L transferred to 3 different UPI IDs",
        "Victim connected to free WiFi 2 days ago",
        "Phone was physically with victim",
    ],
}
