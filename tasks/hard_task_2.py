"""
Hard Task 2: Crypto Fraud with Network Analysis

Sophisticated cryptocurrency fraud involving fake exchange, money laundering
through multiple wallets, and international network.

Difficulty: Hard
- Complex money trail across crypto and fiat
- Multiple red herrings (legitimate-looking exchange features)
- Requires network analysis to uncover full scope
- Contradictory evidence about exchange legitimacy
"""

task = {
    "name": "hard_crypto_laundering",
    "difficulty": "hard",
    "description": "Investigate cryptocurrency fraud with international money laundering network.",
    "category": "crypto_fraud",
    
    "initial_observation": {
        "complaint_text": (
            "I have been using a cryptocurrency exchange called 'BlockSecure Exchange' for "
            "6 months. I deposited a total of Rs 12,00,000 through bank transfers and UPI. "
            "The platform showed my portfolio growing to Rs 18,50,000. Two weeks ago, they "
            "announced a 'security upgrade' and asked all users to transfer funds to a new "
            "wallet address for 'enhanced protection'. I transferred my entire portfolio. "
            "After the transfer, the exchange website went offline for 3 days. When it came "
            "back, my account showed zero balance and customer support says it's a 'technical "
            "glitch'. The exchange claims to be registered in Singapore with office at "
            "150 Cecil Street. I paid through UPI to blocksecure@icici and bank transfer "
            "to ICICI account. The exchange URL is blocksecure-exchange.io. I found 3 other "
            "users on Twitter with the same issue. The blockchain explorer shows my transferred "
            "crypto was split across 15 different wallets within hours."
        ),
        "complaint_category": "crypto_fraud",
        "phone_number": "+65-8123-4567",
        "transaction_amount": 1200000.0,
        "upi_id": "blocksecure@icici",
        "ip_address": "104.21.45.178",
        "email_address": "support@blocksecure-exchange.io",
        "suspect_domain": "blocksecure-exchange.io",
        "previous_reports": 0,
        "victim_age": 31,
        "victim_location": "Mumbai, Maharashtra",
        "digital_literacy_level": "high",
        "reported_timestamp": "2026-03-28T09:00:00Z",
        "transaction_method": "bank_transfer_and_upi",
        "device_type": "MacBook Pro",
    },
    
    "ground_truth": {
        "fraud_type": "crypto_fraud",
        "risk_level": "critical",
        "recommended_action": "seize_assets",
        "relevant_tools": [
            "domain_whois", "trace_transaction", "analyze_fraud_network",
            "check_previous_reports", "bank_bin_lookup", "lookup_phone_reputation"
        ],
        "red_herring_tools": ["device_fingerprint", "ip_geolocation"],
        "min_optimal_steps": 5,
        "max_steps": 10,
    },
    
    "hidden_evidence": {
        "domain_whois": {
            "domain": "blocksecure-exchange.io",
            "registrar": "Namecheap",
            "creation_date": "2025-08-20",
            "expiry_date": "2026-08-20",
            "registrant_country": "Panama",
            "registrant_name": "PrivacyGuard (WHOIS proxy)",
            "ssl_certificate": "Let's Encrypt (valid)",
            "hosting_provider": "Cloudflare",
            "age_days": 220,
            "registrant_email": "domains@privacyguard.io",
            "contradiction": "Domain uses privacy proxy (common for both legitimate and fraudulent sites)",
            "singapore_registration": "No MAS (Monetary Authority of Singapore) license found",
            "verdict": "Claims Singapore registration but no MAS license - WHOIS hidden behind proxy in Panama"
        },
        "trace_transaction": {
            "fiat_transactions": [
                {"type": "UPI", "amount": 200000, "to": "blocksecure@icici", "date": "2025-10-15"},
                {"type": "NEFT", "amount": 500000, "to": "ICICI-XXXX3456", "date": "2025-11-20"},
                {"type": "NEFT", "amount": 500000, "to": "ICICI-XXXX3456", "date": "2026-01-10"}
            ],
            "crypto_trail": {
                "initial_wallet": "0x7a3b...f8e2",
                "split_to_wallets": 15,
                "mixer_used": True,
                "final_destinations": ["Binance hot wallet", "Unknown wallet (likely cold storage)"],
                "total_laundered": 1200000.0
            },
            "receiver_account_holder": "BlockSecure Technologies LLP",
            "account_status": "Frozen by ICICI Bank on complaint",
            "verdict": "Fiat collected via Indian bank, converted to crypto, laundered through mixer to 15 wallets"
        },
        "analyze_fraud_network": {
            "network_size": 892,
            "total_collected_inr": 156000000.0,
            "total_collected_crypto_usd": 450000.0,
            "linked_platforms": ["BlockSecure Exchange", "CoinSafe Pro", "BitGuard Trading"],
            "linked_wallets": 47,
            "linked_bank_accounts": 12,
            "geographic_spread": ["India", "Singapore", "UAE", "Nigeria"],
            "exchange_license": "None (unregistered in any jurisdiction)",
            "interpol_notice": True,
            "key_suspects": ["BlockSecure Technologies LLP", "Zhang Wei (Director)", "Prashant Gupta (India Operations)"],
            "money_laundering_method": "Fiat -> Crypto -> Mixer -> Multiple wallets -> Foreign exchange cashout",
            "verdict": "International fraud network with 892 victims across 4 countries, Rs 15.6Cr + $450K collected, Interpol notice issued"
        },
        "check_previous_reports": {
            "phone_reports": 12,
            "domain_reports": 145,
            "total_victims": 892,
            "total_amount_lost": 156000000.0,
            "active_investigation": True,
            "case_numbers": ["CC/MH/2026/00567", "INTERPOL-2026-CF-0089"],
            "enforcement_actions": ["ICICI account frozen", "Interpol Red Notice pending"],
            "verdict": "Major international case with Interpol involvement - Rs 15.6Cr fraud"
        },
        "bank_bin_lookup": {
            "account_holder": "BlockSecure Technologies LLP",
            "bank": "ICICI Bank",
            "branch": "BKC, Mumbai",
            "account_type": "Current",
            "account_age_months": 8,
            "llp_registration": "Delhi",
            "directors": ["Prashant Gupta", "Zhang Wei"],
            "gst_number": "Not found",
            "suspicious_pattern": "High volume deposits with immediate crypto purchases",
            "verdict": "Shell LLP used for collecting fiat and converting to crypto"
        },
        "lookup_phone_reputation": {
            "phone_number": "+65-8123-4567",
            "carrier": "Singtel",
            "type": "VoIP",
            "spam_reports": 12,
            "categories": ["crypto_scam", "investment_fraud"],
            "risk_score": 0.82,
            "verdict": "Singapore VoIP number with 12 crypto fraud reports"
        },
        "device_fingerprint": {
            "device_id": "MacBook-victim",
            "os_version": "macOS 15.3",
            "browser": "Safari 19",
            "verdict": "Victim's device - clean, not compromised (red herring for this case type)"
        },
        "ip_geolocation": {
            "ip_address": "104.21.45.178",
            "country": "United States",
            "isp": "Cloudflare Inc.",
            "is_cdn": True,
            "verdict": "Cloudflare CDN - does not reveal actual server location (red herring)"
        },
    },
    
    "evidence_chains": {
        "domain_whois": ["No MAS Singapore license", "WHOIS proxy in Panama"],
        "trace_transaction": ["Fiat to crypto to mixer", "15 destination wallets", "Account frozen"],
        "analyze_fraud_network": ["892 victims across 4 countries", "Interpol notice", "Rs 15.6Cr + $450K"],
        "check_previous_reports": ["Interpol Red Notice pending", "ICICI account frozen"],
        "bank_bin_lookup": ["Shell LLP with no GST", "Directors: Prashant Gupta, Zhang Wei"],
        "lookup_phone_reputation": ["Singapore VoIP with 12 reports"],
    },
    
    "contradictions": {
        "domain_whois": ["220-day old domain with valid SSL looks legitimate BUT no exchange license in any jurisdiction"],
        "trace_transaction": ["Platform showed growing portfolio BUT crypto was being laundered through mixer in real-time"],
        "ip_geolocation": ["Cloudflare US IP tells nothing about actual server - misleading for investigation"],
    },
    
    "initial_leads": [
        "Exchange went offline after 'security upgrade' transfer request",
        "Portfolio shows zero after wallet transfer",
        "Claims Singapore registration at 150 Cecil Street",
        "Crypto split across 15 wallets within hours",
        "3 other users with same issue on Twitter",
        "UPI and bank transfer to ICICI account",
    ],
}
