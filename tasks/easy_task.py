"""
Easy Task 1: Phishing Link Attack

A straightforward phishing case where the victim clicked a malicious link
and entered banking credentials on a fake website.

Difficulty: Easy
- Clear evidence trail
- No red herrings
"""

task = {
    "name": "easy_phishing_link",
    "difficulty": "easy",
    "description": "Investigate a phishing attack via fraudulent bank link sent through SMS.",
    "category": "social_engineering",
    
    "initial_observation": {
        "complaint_text": (
            "I received an SMS claiming to be from State Bank of India saying my account "
            "would be blocked unless I verified my details immediately. The message contained "
            "a link to 'sbi-secure-verify.xyz'. I clicked it and entered my account number, "
            "password, and OTP. Within 30 minutes, Rs 45,000 was debited from my account "
            "through two UPI transactions to unknown IDs. I am a retired teacher and this "
            "was my pension money."
        ),
        "complaint_category": "phishing",
        "phone_number": "+91-98765-43210",
        "transaction_amount": 45000.0,
        "upi_id": "fraudster123@ybl",
        "ip_address": "103.45.67.89",
        "email_address": None,
        "suspect_domain": "sbi-secure-verify.xyz",
        "previous_reports": 0,
        "victim_age": 62,
        "victim_location": "Bhopal, Madhya Pradesh",
        "digital_literacy_level": "low",
        "reported_timestamp": "2026-03-15T14:30:00Z",
        "transaction_method": "UPI",
        "device_type": "Android smartphone",
    },
    
    "ground_truth": {
        "fraud_type": "phishing",
        "risk_level": "high",
        "recommended_action": "freeze_account",
        "relevant_tools": ["domain_whois", "lookup_phone_reputation", "trace_transaction"],
        "red_herring_tools": [],
        "min_optimal_steps": 3,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "domain_whois": {
            "domain": "sbi-secure-verify.xyz",
            "registrar": "NameCheap Inc.",
            "creation_date": "2026-03-10",
            "expiry_date": "2027-03-10",
            "registrant_country": "Nigeria",
            "registrant_email": "randomuser891@protonmail.com",
            "name_servers": ["ns1.shady-hosting.com", "ns2.shady-hosting.com"],
            "ssl_certificate": "self-signed",
            "age_days": 5,
            "verdict": "Newly registered domain mimicking SBI - high phishing risk"
        },
        "lookup_phone_reputation": {
            "phone_number": "+91-98765-43210",
            "carrier": "Jio",
            "type": "mobile",
            "spam_reports": 47,
            "first_reported": "2026-03-12",
            "categories": ["phishing", "bank_fraud"],
            "risk_score": 0.92,
            "verdict": "Known spam number with 47 phishing reports in 3 days"
        },
        "trace_transaction": {
            "transaction_id": "TXN20260315143500",
            "amount": 45000.0,
            "sender_upi": "victim_pension@sbi",
            "receiver_upi": "fraudster123@ybl",
            "receiver_bank": "Yes Bank",
            "receiver_account_age_days": 7,
            "transaction_time": "2026-03-15T14:35:00Z",
            "ip_of_transaction": "103.45.67.89",
            "device_fingerprint": "Android-Generic-Emulator",
            "split_transactions": True,
            "verdict": "Funds sent to newly created mule account, likely part of fraud ring"
        },
        "ip_geolocation": {
            "ip_address": "103.45.67.89",
            "country": "India",
            "state": "Maharashtra",
            "city": "Mumbai",
            "isp": "DigitalOcean LLC",
            "is_vpn": False,
            "is_datacenter": True,
            "threat_score": 0.75,
            "verdict": "Datacenter IP, not a residential connection - suspicious for banking"
        },
        "check_previous_reports": {
            "phone_reports": 47,
            "domain_reports": 23,
            "upi_reports": 5,
            "total_victims": 31,
            "total_amount_lost": 1450000.0,
            "active_investigation": True,
            "case_number": "CC/MH/2026/00342",
            "verdict": "Active investigation with 31 victims and Rs 14.5L total loss"
        },
    },
    
    "evidence_chains": {
        "domain_whois": ["Domain registered 5 days ago from Nigeria", "Self-signed SSL certificate"],
        "lookup_phone_reputation": ["47 spam reports in 3 days", "Known phishing number"],
        "trace_transaction": ["Mule account at Yes Bank, 7 days old", "Emulator device fingerprint"],
    },
    
    "initial_leads": [
        "Suspicious SMS with link to sbi-secure-verify.xyz",
        "Two UPI transactions totaling Rs 45,000",
        "Phone number: +91-98765-43210",
    ],
}
