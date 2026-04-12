"\"\"\"
Expert Task 2: Ransomware Attribution & C2 Server Tracking

- Advanced persistent threat (APT) investigation
- C2 server infrastructure mapping
- Malware reverse engineering indicators
- Attribution to specific threat actor group
\"\"\"

task = {
    \"name\": \"expert_ransomware_attribution\",
    \"description\": \"Advanced ransomware attack requiring attribution and C2 infrastructure takedown\",
    \"difficulty\": \"expert\",
    \"category\": \"ransomware_attack\",
    
    \"initial_observation\": {
        \"complaint_text\": \"Our company's entire IT infrastructure was encrypted by ransomware at 2:47 AM. A ransom note appeared demanding ₹8 crore (approximately $960,000 USD) in Bitcoin to be paid within 72 hours or the decryption key would be destroyed. The note is signed 'DarkPhoenix Collective'. Our security team identified the initial infection vector as a spear-phishing email sent to our CFO containing a weaponized PDF exploit (CVE-2026-1337). The malware established persistence, spread laterally across our network for 3 weeks before triggering the encryption. Network logs show communication with multiple Command & Control (C2) servers in 5 different countries. The ransomware uses military-grade AES-256 encryption. Forensic analysis reveals the malware binary contains Russian language strings and was compiled on a machine with timezone UTC+3 (Moscow time). The Bitcoin wallet provided has already received 14 previous ransom payments totaling ₹120 crore. We need to identify the threat actors and coordinate with law enforcement for C2 server takedown.\",
        \"complaint_category\": \"ransomware_attack\",
        \"phone_number\": None,
        \"transaction_amount\": 80000000.0,  # ₹8 crore ransom demand
        \"upi_id\": None,
        \"ip_address\": \"185.220.101.47\",  # Primary C2 server
        \"email_address\": \"cfo@victimcompany.com\",  # Phishing target
        \"suspect_domain\": \"secure-cloudupdate.info\",  # C2 domain
        \"previous_reports\": 14,
        \"victim_age\": None,
        \"victim_location\": \"Bengaluru, Karnataka (Corporate HQ)\",
        \"digital_literacy_level\": \"high\",
        \"reported_timestamp\": \"2026-04-11T02:47:00Z\",
        \"transaction_method\": \"Bitcoin ransom payment\",
        \"device_type\": \"Windows 11 Enterprise workstations (347 infected)\",
        
        # Expert-level fields
        \"ransomware_family\": \"DarkPhoenix\",
        \"encryption_algorithm\": \"AES-256 + RSA-4096\",
        \"initial_infection\": \"Spear-phishing email with weaponized PDF (CVE-2026-1337)\",
        \"dwell_time\": \"21 days\",  # Time between infection and encryption
        \"lateral_movement_detected\": True,
        \"systems_encrypted\": 347,
        \"data_exfiltration_detected\": True,
        \"exfiltrated_data_size\": \"2.7 TB\",
        \"c2_servers_identified\": 5,
        \"bitcoin_wallet\": \"bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq\",
        \"ransom_deadline\": \"72 hours\",
        \"threat_actor_signature\": \"DarkPhoenix Collective\",
    },
    
    \"hidden_evidence\": {
        \"analyze_malware_sample\": {
            \"malware_family\": \"DarkPhoenix Ransomware v2.4\",
            \"file_hash_md5\": \"d41d8cd98f00b204e9800998ecf8427e\",
            \"file_hash_sha256\": \"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\",
            \"compilation_timestamp\": \"2026-03-15 14:22:31 UTC+3\",
            \"language_strings\": [\"Russian\", \"English\"],
            \"encryption\": \"AES-256-CBC + RSA-4096 public key\",
            \"obfuscation\": \"Heavy code obfuscation + anti-debugging + VM detection\",
            \"persistence_mechanism\": \"Windows Registry Run key + Scheduled Task + WMI Event Subscription\",
            \"lateral_movement\": \"PsExec, WMI, SMB exploits (EternalBlue variant)\",
            \"data_exfiltration\": \"HTTPS to C2 servers before encryption\",
            \"ransom_note_file\": \"README_DARKPHOENIX.txt\",
            \"code_similarities\": \"85% code overlap with BlackCat ransomware family\",
            \"attribution_indicators\": \"Timezone UTC+3, Russian compiler version, Cyrillic comments in binary\"
        },
        
        \"trace_c2_infrastructure\": {
            \"primary_c2\": \"185.220.101.47 (secure-cloudupdate.info)\",
            \"backup_c2_servers\": [
                \"198.51.100.23 (backup-service-cdn.net)\",
                \"203.0.113.89 (global-update-mirror.org)\",
                \"192.0.2.156 (cdn-fastdelivery.biz)\",
                \"93.184.216.34 (cloud-security-patch.info)\"
            ],
            \"hosting_providers\": [\"BulletproofHost (Russia)\", \"ShieldVPS (Moldova)\", \"AnonymousCloud (Seychelles)\"],
            \"registration_privacy\": \"All domains registered with WhoisGuard privacy protection\",
            \"ssl_certificates\": \"Self-signed certificates with suspicious CN='Microsoft Update Service'\",
            \"traffic_pattern\": \"Encrypted HTTPS with custom SSL pinning\",
            \"c2_protocol\": \"Custom binary protocol over HTTPS (port 443)\",
            \"infrastructure_age\": \"Domains registered 4-6 months ago\",
            \"shared_infrastructure\": \"Same C2 servers used by REvil, BlackCat, and LockBit ransomware families\"
        },
        
        \"check_previous_reports\": {
            \"total_reports\": 14,
            \"linked_victims\": [
                \"Indian healthcare provider (₹5 crore ransom paid)\",
                \"US manufacturing company ($1.2M ransom paid)\",
                \"European logistics firm (€800K ransom paid)\",
                \"Australian university (AU$900K ransom paid)\"
            ],
            \"attack_pattern\": \"Same TTPs: spear-phishing → lateral movement (21 days) → data exfiltration → encryption\",
            \"ransom_amounts\": \"Range: ₹3 crore to ₹15 crore (based on victim revenue)\",
            \"payment_rate\": \"78% of victims paid (11 out of 14)\",
            \"total_ransoms_collected\": \"₹120 crore ($14.4 million USD)\",
            \"law_enforcement_cases\": \"FBI, Europol, CBI all investigating\"
        },
        
        \"trace_bitcoin_wallet\": {
            \"wallet_address\": \"bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq\",
            \"total_received\": \"₹120 crore ($14.4 million USD) from 14 transactions\",
            \"last_activity\": \"48 hours ago\",
            \"mixing_services\": \"Funds routed through ChipMixer and Wasabi Wallet\",
            \"cash_out_pattern\": \"Converted to Monero (privacy coin), then to fiat via OTC desks\",
            \"linked_wallets\": \"Part of cluster of 23 wallets controlled by same entity\",
            \"blockchain_analysis\": \"Cluster matches known RaaS (Ransomware-as-a-Service) operator wallet patterns\",
            \"attribution\": \"Wallet cluster previously attributed to REvil gang affiliates\"
        },
        
        \"analyze_spearphishing_email\": {
            \"sender_email\": \"microsoft-security@outlook-service.com (spoofed)\",
            \"subject\": \"URGENT: Security Patch Required - Your Action Needed\",
            \"attachment\": \"Critical_Security_Update_April2026.pdf (weaponized)\",
            \"exploit_used\": \"CVE-2026-1337 (Adobe Reader zero-day)\",
            \"email_headers\": \"Originating IP: 45.128.232.11 (VPN exit node in Netherlands)\",
            \"spf_dmarc_check\": \"Failed - email spoofing detected\",
            \"social_engineering\": \"Impersonated Microsoft security team, created urgency\",
            \"target_selection\": \"CFO specifically targeted (high-value target with financial access)\",
            \"campaign_size\": \"Part of larger campaign - 47 similar emails sent to Fortune 500 companies\",
            \"success_rate\": \"3 out of 47 clicked the malicious PDF (6.4% success rate)\"
        },
        
        \"detect_fraud_network\": {
            \"threat_actor_group\": \"DarkPhoenix Collective\",
            \"affiliation\": \"REvil ransomware gang affiliate (RaaS model)\",
            \"operation_model\": \"Ransomware-as-a-Service (RaaS) - DarkPhoenix is a customer of REvil infrastructure\",
            \"revenue_split\": \"70% to DarkPhoenix operators, 30% to REvil platform\",
            \"geographic_origin\": \"Primary operators: Russia, Belarus, Ukraine\",
            \"group_size\": \"Estimated 12-15 core members\",
            \"specializations\": \"Initial access brokers, malware developers, negotiators, money launderers\",
            \"previous_operations\": \"Linked to 47 major ransomware attacks since Dec 2025\",
            \"targeted_sectors\": \"Healthcare, manufacturing, logistics, education, finance\",
            \"sophistication_level\": \"Nation-state equivalent APT capabilities\"
        },
        
        \"check_data_exfiltration\": {
            \"exfiltrated_data_size\": \"2.7 TB\",
            \"exfiltration_timeline\": \"Over 18 days (before encryption trigger)\",
            \"data_types\": [
                \"Customer database (PII for 2.4 million customers)\",
                \"Financial records (5 years)\",
                \"Source code and intellectual property\",
                \"Employee records and contracts\",
                \"Executive email archives\"
            ],
            \"exfiltration_method\": \"HTTPS uploads to C2 servers in 500 MB chunks\",
            \"double_extortion\": True,
            \"leak_site\": \"DarkPhoenix leak site on Tor network (darkphoenix.onion)\",
            \"threat\": \"Data will be published on leak site if ransom not paid\",
            \"GDPR_impact\": \"Massive GDPR violation - potential ₹50 crore fine\",
            \"reputational_damage\": \"Critical - customer PII and trade secrets exposed\"
        },
        
        \"analyze_lateral_movement\": {
            \"initial_foothold\": \"CFO's workstation (WKST-CFO-01)\",
            \"privilege_escalation\": \"Exploited Windows vulnerability (CVE-2026-0842) for SYSTEM access\",
            \"credential_theft\": \"Mimikatz used to dump Active Directory credentials\",
            \"domain_compromise\": \"Full domain admin access achieved within 48 hours\",
            \"lateral_movement_tools\": [\"PsExec\", \"WMI\", \"RDP\", \"SMB\", \"PowerShell Empire\"],
            \"systems_compromised\": \"347 workstations + 23 servers + 8 domain controllers\",
            \"dwell_time\": \"21 days of undetected presence\",
            \"reconnaissance\": \"Network mapping, data discovery, backup location identification\",
            \"backup_sabotage\": \"All backup servers encrypted simultaneously to prevent recovery\"
        },
        
        \"threat_intelligence_lookup\": {
            \"threat_actor\": \"DarkPhoenix Collective\",
            \"first_seen\": \"December 2025\",
            \"attribution_confidence\": \"High (85%)\",
            \"linked_groups\": \"REvil (ransomware platform), Initial Access Broker 'BrutusNet'\",
            \"ttps_mitre_attack\": [
                \"T1566.001 - Spearphishing Attachment\",
                \"T1078 - Valid Accounts\",
                \"T1021 - Remote Services\",
                \"T1486 - Data Encrypted for Impact\",
                \"T1048 - Exfiltration Over Alternative Protocol\"
            ],
            \"iocs_published\": \"347 IOCs (hashes, IPs, domains) published to threat feeds\",
            \"law_enforcement_action\": \"US DOJ indicted 3 members (in absentia), Interpol Red Notice issued\",
            \"reward\": \"$5 million FBI reward for information leading to arrests\"
        },
        
        \"international_cooperation_check\": {
            \"agencies_involved\": [\"FBI\", \"Europol\", \"CBI\", \"Interpol\", \"UK NCSC\"],
            \"joint_task_force\": \"Operation DarkHunter (established Feb 2026)\",
            \"c2_takedown_status\": \"Coordinated takedown planned for 72 hours from now\",
            \"asset_seizures\": \"₹25 crore in cryptocurrency frozen\",
            \"arrests\": \"2 arrests in Eastern Europe (pending extradition)\",
            \"victim_support\": \"Free decryption keys will be distributed after C2 takedown\",
            \"public_advisory\": \"CISA/FBI joint advisory published (AA26-098A)\"
        }
    },
    
    \"ground_truth\": {
        \"fraud_type\": \"ransomware_attack\",
        \"risk_level\": \"critical\",
        \"recommended_action\": \"international_law_enforcement\",
        \"relevant_tools\": [
            \"analyze_malware_sample\",
            \"trace_c2_infrastructure\",
            \"check_previous_reports\",
            \"trace_bitcoin_wallet\",
            \"analyze_spearphishing_email\",
            \"detect_fraud_network\",
            \"check_data_exfiltration\",
            \"analyze_lateral_movement\",
            \"threat_intelligence_lookup\",
            \"international_cooperation_check\"
        ],
        \"red_herring_tools\": [],
        \"min_optimal_steps\": 8,
        \"max_steps\": 15,
        \"complexity_notes\": \"Requires advanced APT investigation: malware analysis + infrastructure mapping + threat attribution + international coordination\"
    },
    
    \"contradictions\": {},
    
    \"evidence_chains\": {
        \"analyze_malware_sample\": [\"Reveals compilation timezone\", \"Links to BlackCat family\"],
        \"trace_c2_infrastructure\": [\"Exposes shared infrastructure with other ransomware families\"],
        \"check_previous_reports\": [\"Shows attack pattern consistency\"],
        \"trace_bitcoin_wallet\": [\"Links to RaaS operator cluster\"],
        \"detect_fraud_network\": [\"Identifies REvil affiliation\"]
    },
    
    \"initial_leads\": [
        \"₹8 crore ransom demand from DarkPhoenix Collective\",
        \"347 systems encrypted with AES-256\",
        \"C2 server communication to 5 different countries\",
        \"2.7 TB of data exfiltrated before encryption\",
        \"14 previous victims paid ₹120 crore total\"
    ]
}
"
