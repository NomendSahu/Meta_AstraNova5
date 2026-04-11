"""
Hard Task 1: Investment Scam with Contradictory Evidence

Complex Ponzi scheme disguised as a legitimate crypto trading platform.
Features contradictory evidence that requires critical analysis.

Difficulty: Hard
- Contradictory evidence (legitimate-looking domain + fraud indicators)
- Red herring tools that waste investigation steps
- Network analysis reveals broader fraud pattern
"""

task = {
    "name": "hard_investment_scam",
    "difficulty": "hard",
    "description": "Investigate a sophisticated investment scam with contradictory evidence and network patterns.",
    "category": "financial_fraud",
    
    "initial_observation": {
        "complaint_text": (
            "I invested Rs 5,00,000 in a platform called 'CryptoGains Pro' over the last 3 months. "
            "The website looked very professional with live charts and a mobile app. Initially, "
            "I earned 15% returns and was able to withdraw Rs 75,000 successfully - which convinced "
            "me it was legitimate. My friend who is a 'senior trader' on the platform introduced me. "
            "Last week I tried to withdraw my full investment plus profits (Rs 7,20,000) and the "
            "platform showed 'withdrawal processing' for 5 days. Then they asked me to pay a "
            "'tax clearance fee' of Rs 1,50,000 to release my funds. When I refused, they blocked "
            "my account. The platform URL is cryptogains-pro.com and I transferred money to "
            "account number at Axis Bank. My friend now says his account is also frozen and he "
            "needs to pay the same fee. The platform's customer support number is +91-85000-99999."
        ),
        "complaint_category": "investment_fraud",
        "phone_number": "+91-85000-99999",
        "transaction_amount": 500000.0,
        "upi_id": "cryptogains_official@axisbank",
        "ip_address": "172.67.182.120",
        "email_address": "support@cryptogains-pro.com",
        "suspect_domain": "cryptogains-pro.com",
        "previous_reports": 0,
        "victim_age": 28,
        "victim_location": "Hyderabad, Telangana",
        "digital_literacy_level": "high",
        "reported_timestamp": "2026-03-25T10:00:00Z",
        "transaction_method": "bank_transfer",
        "device_type": "iPhone",
    },
    
    "ground_truth": {
        "fraud_type": "investment_scam",
        "risk_level": "critical",
        "recommended_action": "seize_assets",
        "relevant_tools": [
            "domain_whois", "trace_transaction", "analyze_fraud_network",
            "check_previous_reports", "lookup_phone_reputation"
        ],
        "red_herring_tools": ["device_fingerprint", "ip_geolocation"],
        "min_optimal_steps": 5,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "domain_whois": {
            "domain": "cryptogains-pro.com",
            "registrar": "GoDaddy",
            "creation_date": "2025-11-15",
            "expiry_date": "2026-11-15",
            "registrant_country": "India",
            "registrant_name": "TechVentures Solutions Pvt Ltd",
            "registrant_email": "admin@techventures-sol.com",
            "ssl_certificate": "Let's Encrypt (valid)",
            "cloudflare_protected": True,
            "age_days": 130,
            "similar_domains_registered": ["cryptogains-global.com", "cryptopro-gains.com", "gains-crypto-pro.com"],
            "contradiction": "Domain looks semi-legitimate (130 days, valid SSL) but multiple similar domains suggest coordinated scam",
            "verdict": "Part of domain cluster - 4 similar domains registered by same entity"
        },
        "trace_transaction": {
            "transactions": [
                {"id": "TXN-INV-001", "amount": 100000, "date": "2025-12-20", "to": "Axis Bank XXXX4567"},
                {"id": "TXN-INV-002", "amount": 150000, "date": "2026-01-10", "to": "Axis Bank XXXX4567"},
                {"id": "TXN-INV-003", "amount": 250000, "date": "2026-02-05", "to": "HDFC Bank XXXX8901"}
            ],
            "withdrawal": {"id": "WD-001", "amount": 75000, "date": "2026-01-25", "status": "completed"},
            "total_invested": 500000,
            "funds_split_to_multiple_accounts": True,
            "receiver_accounts_linked": True,
            "ponzi_indicator": "Early withdrawal funded by new investor deposits",
            "verdict": "Classic Ponzi structure - early returns paid from new investments"
        },
        "analyze_fraud_network": {
            "network_size": 347,
            "total_collected": 47500000.0,
            "total_paid_out": 8200000.0,
            "active_since": "2025-09-01",
            "linked_platforms": ["CryptoGains Pro", "CryptoGains Global", "InvestMax AI"],
            "linked_bank_accounts": 23,
            "geographic_spread": ["Hyderabad", "Bengaluru", "Mumbai", "Delhi", "Chennai"],
            "referral_scheme": True,
            "mlm_structure": True,
            "key_suspects": ["TechVentures Solutions Pvt Ltd", "Rajiv Mehta (Director)"],
            "verdict": "Large-scale Ponzi network with 347 victims across 5 cities, Rs 4.75Cr collected"
        },
        "check_previous_reports": {
            "phone_reports": 34,
            "domain_reports": 67,
            "total_victims": 347,
            "total_amount_lost": 47500000.0,
            "active_investigation": True,
            "case_numbers": ["CC/TS/2026/00201", "CC/KA/2026/00178", "CC/MH/2026/00445"],
            "enforcement_directorate_case": True,
            "verdict": "Under ED investigation - Rs 4.75Cr fraud across 3 states"
        },
        "lookup_phone_reputation": {
            "phone_number": "+91-85000-99999",
            "carrier": "Jio",
            "type": "VoIP",
            "spam_reports": 34,
            "categories": ["investment_fraud", "crypto_scam"],
            "risk_score": 0.88,
            "verdict": "VoIP number with 34 investment fraud reports"
        },
        "device_fingerprint": {
            "device_id": "iPhone-victim-device",
            "os_version": "iOS 18.2",
            "installed_apps_suspicious": [],
            "verdict": "Victim's device - clean, no malware. Not relevant to this investigation type (red herring)"
        },
        "ip_geolocation": {
            "ip_address": "172.67.182.120",
            "country": "United States",
            "isp": "Cloudflare Inc.",
            "is_vpn": False,
            "is_datacenter": True,
            "is_cdn": True,
            "verdict": "Cloudflare CDN IP - only shows hosting provider, not actual server location (red herring)"
        },
    },
    
    "evidence_chains": {
        "domain_whois": ["4 similar domains by same entity", "TechVentures Solutions linked"],
        "trace_transaction": ["Early withdrawal funded by new deposits", "Funds split to multiple accounts"],
        "analyze_fraud_network": ["347 victims across 5 cities", "MLM/referral structure", "Rs 4.75Cr collected"],
        "check_previous_reports": ["Under ED investigation", "Multi-state operation"],
        "lookup_phone_reputation": ["VoIP number with 34 fraud reports"],
    },
    
    "contradictions": {
        "domain_whois": ["Domain has valid SSL and is 130 days old (looks legitimate) BUT 4 similar domains suggest coordinated operation"],
        "trace_transaction": ["Initial withdrawal of Rs 75K was successful (trust-building tactic) BUT this is classic Ponzi behavior"],
        "ip_geolocation": ["IP resolves to Cloudflare US - this is just CDN, not actual fraud location"],
    },
    
    "initial_leads": [
        "Professional-looking platform with live charts",
        "Initial 15% returns and successful withdrawal (trust building)",
        "'Tax clearance fee' demand to release funds",
        "Friend's account also frozen (MLM structure)",
        "Platform URL: cryptogains-pro.com",
        "Support number: +91-85000-99999",
    ],
}
