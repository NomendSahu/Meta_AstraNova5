"\"\"\"
Expert Task 1: Crypto Money Laundering via Mixer Network

- Multi-stage transaction tracing through crypto mixers
- Cross-chain analysis (BTC → ETH → USDT)
- Shell company identification
- International coordination required
\"\"\"

task = {
    \"name\": \"expert_crypto_laundering\",
    \"description\": \"Large-scale cryptocurrency laundering operation through mixer networks\",
    \"difficulty\": \"expert\",
    \"category\": \"crypto_fraud\",
    
    \"initial_observation\": {
        \"complaint_text\": \"We are a cryptocurrency exchange and detected suspicious activity. A user deposited ₹2.5 crore (approximately $300,000 USD) via bank transfer, immediately converted to Bitcoin, and withdrew to an unknown wallet. The funds then moved through 3 different mixer services (ChipMixer, CoinJoin, TornadoCash clone) before being converted to Ethereum, then USDT, and finally withdrawn to multiple accounts in 47 different countries. Transaction patterns suggest automated bot activity. The original deposit came from a shell company registered in Seychelles. We suspect this is part of a larger money laundering ring connected to ransomware payments. IP addresses show VPN usage from 12 different countries within 24 hours.\",
        \"complaint_category\": \"crypto_money_laundering\",
        \"phone_number\": None,
        \"transaction_amount\": 25000000.0,  # ₹2.5 crore
        \"upi_id\": None,
        \"ip_address\": \"45.142.214.97\",  # VPN exit node
        \"email_address\": \"admin@oceanwave-holdings.sc\",
        \"suspect_domain\": \"oceanwave-holdings.sc\",
        \"previous_reports\": 8,
        \"victim_age\": None,
        \"victim_location\": \"Mumbai, Maharashtra (Exchange HQ)\",
        \"digital_literacy_level\": \"high\",
        \"reported_timestamp\": \"2026-04-10T03:15:00Z\",
        \"transaction_method\": \"Crypto (BTC → ETH → USDT)\",
        \"device_type\": \"API automated trading bot\",
        
        # Expert-level fields
        \"crypto_wallet_addresses\": [
            \"bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh\",  # Initial BTC deposit
            \"0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb\",    # ETH conversion
        ],
        \"mixer_services_used\": [\"ChipMixer\", \"CoinJoin\", \"TornadoCash-clone\"],
        \"countries_involved\": 47,
        \"shell_company_name\": \"OceanWave Holdings Ltd.\",
        \"shell_company_registration\": \"Seychelles\",
        \"total_hops\": 23,  # Number of wallet hops
        \"time_to_cash_out\": \"4.2 hours\",
        \"bot_detected\": True,
        \"ransomware_connection_suspected\": True,
    },
    
    \"hidden_evidence\": {
        \"trace_crypto_transaction\": {
            \"status\": \"multi_hop_detected\",
            \"initial_wallet\": \"bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh\",
            \"total_hops\": 23,
            \"mixers_used\": [\"ChipMixer (5 hops)\", \"CoinJoin (8 hops)\", \"TornadoCash-clone (10 hops)\"],
            \"final_destinations\": \"47 wallets across 47 countries\",
            \"total_amount_laundered\": \"₹2.5 crore ($300,000 USD)\",
            \"blockchain_analysis\": \"Tornado Cash-like pattern detected. Funds split into 0.1 BTC increments to evade detection.\",
            \"red_flag\": \"Automated bot executed all transactions within 4.2 hours. Human intervention unlikely.\"
        },
        
        \"check_previous_reports\": {
            \"total_reports\": 8,
            \"linked_cases\": [
                \"Case #CR-2026-0891: Ransomware payment to REvil gang via same wallet chain\",
                \"Case #CR-2026-1203: Phishing scam proceeds laundered through OceanWave Holdings\",
                \"Case #CR-2026-1456: Investment scam funds (₹1.2 crore) routed via same mixer network\"
            ],
            \"pattern\": \"All 8 previous reports involved same shell company and mixer sequence.\",
            \"interpol_alert\": \"Active investigation by Interpol for cross-border money laundering (Case #IL-2026-447)\"
        },
        
        \"domain_whois\": {
            \"domain\": \"oceanwave-holdings.sc\",
            \"registrar\": \"Privacy Protect LLC (anonymous registration)\",
            \"registration_date\": \"2025-11-03\",
            \"registrant_country\": \"Seychelles\",
            \"name_servers\": [\"ns1.vpn-shield.ru\", \"ns2.vpn-shield.ru\"],
            \"red_flag\": \"Domain registered 5 months ago. Russian VPN service used for DNS. Likely front company.\",
            \"similar_domains\": [\"oceanwave-capital.sc\", \"oceanwave-investments.sc\", \"oceanwave-trading.sc\"],
            \"all_registered_same_day\": True
        },
        
        \"ip_geolocation\": {
            \"ip\": \"45.142.214.97\",
            \"location\": \"Moscow, Russia (VPN exit node)\",
            \"vpn_service\": \"PrivacyShield VPN\",
            \"real_origin\": \"Unknown (masked by VPN)\",
            \"connection_log\": \"IP changed 12 times in 24 hours across 12 countries\",
            \"countries\": [\"Russia\", \"Netherlands\", \"Singapore\", \"USA\", \"Germany\", \"UK\", \"Japan\", \"Brazil\", \"India\", \"UAE\", \"Switzerland\", \"Hong Kong\"],
            \"red_flag\": \"Professional-grade VPN obfuscation. Likely state-sponsored or organized crime.\"
        },
        
        \"detect_fraud_network\": {
            \"network_type\": \"International crypto laundering ring\",
            \"nodes_identified\": 47,
            \"central_hub\": \"OceanWave Holdings Ltd. (Seychelles shell company)\",
            \"connected_entities\": [
                \"REvil ransomware gang (Russia)\",
                \"DarkSide ransomware operators (Eastern Europe)\",
                \"Phishing-as-a-Service platform 'PhishKing'\",
                \"Investment scam call centers (Noida, India)\"
            ],
            \"estimated_total_laundered\": \"₹450 crore ($54 million USD) since Nov 2025\",
            \"sophistication_level\": \"Extremely high - military-grade encryption, multi-jurisdictional shell companies\",
            \"law_enforcement\": \"FBI, Interpol, CBI all have active investigations\"
        },
        
        \"analyze_blockchain\": {
            \"chains_analyzed\": [\"Bitcoin\", \"Ethereum\", \"USDT (Tether)\"],
            \"mixer_detection\": \"Confirmed: CoinJoin transactions at blocks #782,441 and #782,449\",
            \"peel_chain_identified\": True,
            \"peel_chain_hops\": 23,
            \"dust_attack_detected\": False,
            \"time_analysis\": \"All transactions occurred between 03:15 and 07:27 UTC (4.2 hours)\",
            \"bot_signature\": \"Transactions executed every 11.2 minutes (automated script pattern)\",
            \"final_cash_out\": \"USDT converted to fiat via 47 different OTC desks in 47 countries\"
        },
        
        \"check_shell_company\": {
            \"company_name\": \"OceanWave Holdings Ltd.\",
            \"registration\": \"Seychelles International Business Company (IBC)\",
            \"registration_date\": \"2025-11-03\",
            \"directors\": \"Nominee directors (privacy-protected)\",
            \"shareholders\": \"Bearer shares (anonymous)\",
            \"business_activity\": \"Declared: Investment consulting. Actual: Money laundering front.\",
            \"related_companies\": [
                \"OceanWave Capital Ltd. (registered same day)\",
                \"OceanWave Investments Ltd. (registered same day)\",
                \"OceanWave Trading Ltd. (registered same day)\"
            ],
            \"red_flag\": \"Classic offshore shell setup. No real office, no employees, no legitimate business.\"
        },
        
        \"trace_ransomware_connection\": {
            \"ransomware_families\": [\"REvil\", \"DarkSide\", \"BlackCat\"],
            \"ransom_payments_linked\": 14,
            \"total_ransom_amount\": \"₹180 crore ($21.6 million USD)\",
            \"payment_flow\": \"Ransomware victims → BTC wallets → ChipMixer → OceanWave shell company → Fiat cash-out\",
            \"victim_organizations\": [\"Indian hospital network\", \"US pipeline company\", \"European logistics firm\"],
            \"attribution\": \"Payment patterns match REvil gang money laundering playbook\",
            \"threat_level\": \"Critical - Active ongoing ransomware operations\"
        },
        
        \"international_cooperation_check\": {
            \"agencies_involved\": [\"FBI\", \"Interpol\", \"CBI\", \"Europol\", \"Singaporean Police\"],
            \"case_status\": \"Active multi-national investigation\",
            \"arrest_warrants\": \"3 warrants issued (Russia, Belarus, India)\",
            \"suspects_identified\": 7,
            \"asset_seizures\": \"₹45 crore frozen across 12 jurisdictions\",
            \"cooperation_level\": \"High - joint task force established\"
        }
    },
    
    \"ground_truth\": {
        \"fraud_type\": \"crypto_money_laundering\",
        \"risk_level\": \"critical\",
        \"recommended_action\": \"international_law_enforcement\",
        \"relevant_tools\": [
            \"trace_crypto_transaction\",
            \"check_previous_reports\",
            \"domain_whois\",
            \"ip_geolocation\",
            \"detect_fraud_network\",
            \"analyze_blockchain\",
            \"check_shell_company\",
            \"trace_ransomware_connection\",
            \"international_cooperation_check\"
        ],
        \"red_herring_tools\": [],
        \"min_optimal_steps\": 7,
        \"max_steps\": 15,
        \"complexity_notes\": \"Requires multi-dimensional analysis: blockchain forensics + corporate investigation + international coordination\"
    },
    
    \"contradictions\": {},
    
    \"evidence_chains\": {
        \"trace_crypto_transaction\": [\"Leads to mixer services\", \"Reveals bot automation\"],
        \"check_previous_reports\": [\"Links to ransomware cases\", \"Reveals pattern\"],
        \"domain_whois\": [\"Exposes shell company network\"],
        \"detect_fraud_network\": [\"Identifies central hub\", \"Reveals international scope\"]
    },
    
    \"initial_leads\": [
        \"₹2.5 crore crypto deposit from Seychelles shell company\",
        \"Funds passed through 3 mixer services\",
        \"VPN usage from 12 countries in 24 hours\",
        \"8 previous reports linked to same entity\"
    ]
}
"
