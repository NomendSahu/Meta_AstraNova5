"""
Easy Task 2: Vishing (Voice Phishing) Attack

A social engineering case where the victim was called by someone
impersonating a bank executive and tricked into sharing OTP.

Difficulty: Easy
- Clear phone-based fraud pattern
- Linear investigation flow
- 2-3 tools needed
"""

task = {
    "name": "easy_vishing_call",
    "difficulty": "easy",
    "description": "Investigate a vishing attack where caller impersonated bank executive.",
    "category": "social_engineering",
    
    "initial_observation": {
        "complaint_text": (
            "I received a call from someone claiming to be an HDFC Bank manager named "
            "'Mr. Sharma'. He said my credit card was being used for a suspicious purchase "
            "of Rs 89,000 in Dubai and needed my CVV and OTP to block it. He sounded very "
            "professional and knew my card's last 4 digits. I panicked and shared the OTP. "
            "Immediately, Rs 67,500 was charged to my credit card for an online purchase "
            "I never made. The caller's number showed as +91-22-6789-0123."
        ),
        "complaint_category": "vishing",
        "phone_number": "+91-22-6789-0123",
        "transaction_amount": 67500.0,
        "upi_id": None,
        "ip_address": None,
        "email_address": None,
        "suspect_domain": None,
        "previous_reports": 0,
        "victim_age": 45,
        "victim_location": "Pune, Maharashtra",
        "digital_literacy_level": "medium",
        "reported_timestamp": "2026-03-18T16:45:00Z",
        "transaction_method": "credit_card",
        "device_type": "iPhone",
    },
    
    "ground_truth": {
        "fraud_type": "vishing",
        "risk_level": "high",
        "recommended_action": "block_phone",
        "relevant_tools": ["lookup_phone_reputation", "check_previous_reports", "bank_bin_lookup"],
        "red_herring_tools": [],
        "min_optimal_steps": 3,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "lookup_phone_reputation": {
            "phone_number": "+91-22-6789-0123",
            "carrier": "BSNL",
            "type": "VoIP",
            "spam_reports": 156,
            "first_reported": "2026-02-01",
            "categories": ["vishing", "bank_impersonation"],
            "risk_score": 0.98,
            "call_pattern": "High volume during business hours",
            "verdict": "VoIP number with 156 vishing reports - call center fraud"
        },
        "check_previous_reports": {
            "phone_reports": 156,
            "domain_reports": 0,
            "upi_reports": 0,
            "total_victims": 89,
            "total_amount_lost": 5670000.0,
            "active_investigation": True,
            "case_number": "CC/MH/2026/00298",
            "linked_call_centers": ["Noida sector 62 operation"],
            "verdict": "Linked to known call center fraud ring in Noida with 89 victims"
        },
        "bank_bin_lookup": {
            "card_network": "Visa",
            "issuing_bank": "HDFC Bank",
            "card_type": "Credit",
            "category": "Gold",
            "merchant_charged": "Electronics-Store-Dubai-AE",
            "merchant_mcc": "5732",
            "merchant_country": "UAE",
            "chargeback_eligible": True,
            "verdict": "International transaction to electronics store in UAE - card-not-present fraud"
        },
        "trace_transaction": {
            "transaction_id": "CC20260318164500",
            "amount": 67500.0,
            "merchant": "ELECTRONICS-STORE-DUBAI-AE",
            "transaction_type": "card_not_present",
            "authorization_method": "OTP",
            "ip_of_merchant": "185.220.101.45",
            "verdict": "Card-not-present international transaction using stolen OTP"
        },
    },
    
    "evidence_chains": {
        "lookup_phone_reputation": ["VoIP number used by call center", "156 prior reports"],
        "check_previous_reports": ["Linked to Noida call center ring"],
        "bank_bin_lookup": ["International CNP transaction to UAE"],
    },
    
    "initial_leads": [
        "Caller impersonated HDFC Bank manager",
        "Caller knew last 4 digits of credit card",
        "Rs 67,500 unauthorized credit card charge",
    ],
}
