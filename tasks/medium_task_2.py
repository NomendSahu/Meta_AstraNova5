"""
Medium Task 2: SIM Swap Attack

Attacker performed a SIM swap to take over victim's phone number
and drain bank accounts. Requires identifying telecom-level fraud.

Difficulty: Medium
- Requires understanding of SIM swap mechanics
- Multiple evidence correlation needed
- One red herring (IP geolocation suggests domestic, but it's a VPN)
"""

task = {
    "name": "medium_sim_swap",
    "difficulty": "medium",
    "description": "Investigate SIM swap fraud enabling unauthorized bank transfers.",
    "category": "account_takeover",
    
    "initial_observation": {
        "complaint_text": (
            "My phone suddenly lost network signal around 3 PM yesterday. I thought it was "
            "a tower issue. After 2 hours when the signal didn't return, I contacted Airtel "
            "customer care and they said a new SIM was issued for my number at a store in "
            "Delhi - but I live in Chennai and never visited Delhi. By the time I realized, "
            "Rs 3,50,000 was transferred from my HDFC savings account through NEFT to an "
            "account at Punjab National Bank. The fraudster also changed my email and mobile "
            "banking password. I am a small business owner and this was my working capital."
        ),
        "complaint_category": "sim_swap",
        "phone_number": "+91-98410-12345",
        "transaction_amount": 350000.0,
        "upi_id": None,
        "ip_address": "49.36.128.77",
        "email_address": "victim_hdfc@gmail.com",
        "suspect_domain": None,
        "previous_reports": 0,
        "victim_age": 41,
        "victim_location": "Chennai, Tamil Nadu",
        "digital_literacy_level": "medium",
        "reported_timestamp": "2026-03-22T18:00:00Z",
        "transaction_method": "NEFT",
        "device_type": "Android smartphone",
    },
    
    "ground_truth": {
        "fraud_type": "sim_swap",
        "risk_level": "critical",
        "recommended_action": "freeze_account",
        "relevant_tools": [
            "lookup_phone_reputation", "trace_transaction",
            "check_previous_reports", "device_fingerprint"
        ],
        "red_herring_tools": ["ip_geolocation"],
        "min_optimal_steps": 4,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "lookup_phone_reputation": {
            "phone_number": "+91-98410-12345",
            "carrier": "Airtel",
            "type": "mobile",
            "sim_swap_detected": True,
            "sim_swap_date": "2026-03-22T14:55:00Z",
            "sim_swap_location": "Delhi, Connaught Place Airtel Store",
            "original_sim_status": "deactivated",
            "new_sim_iccid": "8991101234567890123",
            "kyc_document_used": "Forged Aadhaar card",
            "verdict": "SIM swap confirmed - new SIM issued in Delhi using forged documents"
        },
        "trace_transaction": {
            "transaction_id": "NEFT20260322153000",
            "amount": 350000.0,
            "sender_account": "HDFC-XXXX5678",
            "receiver_account": "PNB-XXXX9012",
            "receiver_bank": "Punjab National Bank",
            "receiver_branch": "Karol Bagh, Delhi",
            "receiver_account_age_days": 3,
            "beneficiary_name": "Rajesh Kumar (likely fake)",
            "password_changed_before_txn": True,
            "mobile_banking_device_changed": True,
            "verdict": "NEFT to 3-day-old PNB account after credential changes - classic SIM swap cashout"
        },
        "check_previous_reports": {
            "phone_reports": 0,
            "sim_swap_reports_delhi": 14,
            "total_victims": 14,
            "total_amount_lost": 4200000.0,
            "modus_operandi": "Forged KYC at Airtel stores in Delhi",
            "case_number": "CC/DL/2026/00089",
            "suspect_gang": "Delhi SIM swap syndicate",
            "verdict": "Part of 14-victim SIM swap syndicate operating from Delhi"
        },
        "device_fingerprint": {
            "device_id": "ANDROID-new-device-delhi",
            "os_version": "Android 13",
            "location_at_transaction": "Delhi, India",
            "imei": "356938035643809",
            "mobile_banking_app_version": "Latest",
            "first_login_on_device": "2026-03-22T15:10:00Z",
            "verdict": "New device logged into mobile banking from Delhi after SIM swap"
        },
        "ip_geolocation": {
            "ip_address": "49.36.128.77",
            "country": "India",
            "state": "Tamil Nadu",
            "city": "Chennai",
            "isp": "Airtel Broadband",
            "is_vpn": False,
            "is_datacenter": False,
            "threat_score": 0.15,
            "verdict": "Victim's home IP in Chennai - NOT the attacker's location (red herring)"
        },
    },
    
    "evidence_chains": {
        "lookup_phone_reputation": ["SIM swap at Delhi Airtel store", "Forged Aadhaar used"],
        "trace_transaction": ["3-day-old PNB mule account", "Credentials changed before transfer"],
        "check_previous_reports": ["14-victim syndicate in Delhi"],
        "device_fingerprint": ["New device in Delhi accessed mobile banking"],
    },
    
    "contradictions": {
        "ip_geolocation": ["IP shows Chennai (victim's location) but fraud originated from Delhi - this tool is misleading for SIM swap cases"]
    },
    
    "initial_leads": [
        "Phone lost signal at 3 PM",
        "New SIM issued in Delhi without authorization",
        "Rs 3.5L NEFT transfer to PNB account",
        "Mobile banking password changed",
    ],
}
