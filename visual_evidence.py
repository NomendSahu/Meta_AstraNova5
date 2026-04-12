"\"\"\"
Visual Evidence Module

Provides base64-encoded visual artifacts for cybercrime investigations:
- Fake phishing email screenshots
- Fake banking websites
- Network traffic diagrams
- Document scans
- Malware analysis graphs
\"\"\"

import base64

# ============================================================================
# Minimal SVG-based Visual Evidence (Lightweight)
# ============================================================================

def generate_phishing_email_screenshot():
    \"\"\"Generate a fake phishing email screenshot as base64 SVG\"\"\"
    svg_content = '''
<svg width=\"600\" height=\"400\" xmlns=\"http://www.w3.org/2000/svg\">
  <rect width=\"600\" height=\"400\" fill=\"#f5f5f5\"/>
  <rect x=\"0\" y=\"0\" width=\"600\" height=\"60\" fill=\"#d32f2f\"/>
  <text x=\"20\" y=\"40\" font-family=\"Arial\" font-size=\"24\" fill=\"white\" font-weight=\"bold\">🛡️ State Bank Security Alert</text>
  <rect x=\"20\" y=\"80\" width=\"560\" height=\"280\" fill=\"white\" stroke=\"#ccc\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"40\" y=\"120\" font-family=\"Arial\" font-size=\"16\" fill=\"#333\" font-weight=\"bold\">URGENT: Account Security Update Required</text>
  <text x=\"40\" y=\"160\" font-family=\"Arial\" font-size=\"14\" fill=\"#555\">Dear Customer,</text>
  <text x=\"40\" y=\"190\" font-family=\"Arial\" font-size=\"14\" fill=\"#555\">Your account will be BLOCKED in 24 hours due to suspicious activity.</text>
  <text x=\"40\" y=\"220\" font-family=\"Arial\" font-size=\"14\" fill=\"#555\">Click the link below to verify your identity:</text>
  <rect x=\"40\" y=\"240\" width=\"300\" height=\"40\" fill=\"#1976d2\" rx=\"4\"/>
  <text x=\"120\" y=\"267\" font-family=\"Arial\" font-size=\"16\" fill=\"white\" font-weight=\"bold\">Verify Now →</text>
  <text x=\"40\" y=\"310\" font-family=\"Arial\" font-size=\"12\" fill=\"#999\">Link: https://sbi-secure-verify.xyz/login</text>
  <text x=\"40\" y=\"340\" font-family=\"Arial\" font-size=\"12\" fill=\"#d32f2f\" font-weight=\"bold\">⚠️ WARNING: This is a PHISHING attempt</text>
</svg>
'''
    return base64.b64encode(svg_content.encode()).decode()


def generate_network_traffic_diagram():
    \"\"\"Generate a network traffic diagram showing C2 communication\"\"\"
    svg_content = '''
<svg width=\"700\" height=\"500\" xmlns=\"http://www.w3.org/2000/svg\">
  <rect width=\"700\" height=\"500\" fill=\"#1a1a1a\"/>
  <text x=\"20\" y=\"30\" font-family=\"monospace\" font-size=\"18\" fill=\"#00ff00\" font-weight=\"bold\">Network Traffic Analysis - Malware C2 Communication</text>
  
  <!-- Victim Machine -->
  <rect x=\"50\" y=\"200\" width=\"120\" height=\"80\" fill=\"#2c2c2c\" stroke=\"#00ff00\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"70\" y=\"235\" font-family=\"monospace\" font-size=\"14\" fill=\"#00ff00\">💻 Victim PC</text>
  <text x=\"60\" y=\"260\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">192.168.1.105</text>
  
  <!-- C2 Server 1 -->
  <rect x=\"350\" y=\"100\" width=\"140\" height=\"80\" fill=\"#2c2c2c\" stroke=\"#ff3333\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"365\" y=\"135\" font-family=\"monospace\" font-size=\"14\" fill=\"#ff3333\">🌐 C2 Server #1</text>
  <text x=\"360\" y=\"160\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">185.220.101.47</text>
  
  <!-- C2 Server 2 -->
  <rect x=\"350\" y=\"250\" width=\"140\" height=\"80\" fill=\"#2c2c2c\" stroke=\"#ff3333\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"365\" y=\"285\" font-family=\"monospace\" font-size=\"14\" fill=\"#ff3333\">🌐 C2 Server #2</text>
  <text x=\"360\" y=\"310\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">198.51.100.23</text>
  
  <!-- Connection lines -->
  <line x1=\"170\" y1=\"220\" x2=\"350\" y2=\"140\" stroke=\"#ff9800\" stroke-width=\"3\" stroke-dasharray=\"5,5\"/>
  <line x1=\"170\" y1=\"250\" x2=\"350\" y2=\"290\" stroke=\"#ff9800\" stroke-width=\"3\" stroke-dasharray=\"5,5\"/>
  
  <!-- Traffic labels -->
  <text x=\"220\" y=\"170\" font-family=\"monospace\" font-size=\"11\" fill=\"#ff9800\">HTTPS:443 (Encrypted)</text>
  <text x=\"220\" y=\"280\" font-family=\"monospace\" font-size=\"11\" fill=\"#ff9800\">Custom Protocol</text>
  
  <!-- Legend -->
  <rect x=\"530\" y=\"400\" width=\"150\" height=\"80\" fill=\"#2c2c2c\" stroke=\"#666\" stroke-width=\"1\" rx=\"4\"/>
  <text x=\"545\" y=\"425\" font-family=\"monospace\" font-size=\"12\" fill=\"#00ff00\">■ Victim</text>
  <text x=\"545\" y=\"445\" font-family=\"monospace\" font-size=\"12\" fill=\"#ff3333\">■ C2 Server</text>
  <text x=\"545\" y=\"465\" font-family=\"monospace\" font-size=\"12\" fill=\"#ff9800\">-- Traffic</text>
</svg>
'''
    return base64.b64encode(svg_content.encode()).decode()


def generate_blockchain_flow_diagram():
    \"\"\"Generate a blockchain transaction flow diagram for money laundering\"\"\"
    svg_content = '''
<svg width=\"800\" height=\"450\" xmlns=\"http://www.w3.org/2000/svg\">
  <rect width=\"800\" height=\"450\" fill=\"#0a0e27\"/>
  <text x=\"20\" y=\"35\" font-family=\"monospace\" font-size=\"18\" fill=\"#4fc3f7\" font-weight=\"bold\">Blockchain Money Laundering Flow</text>
  
  <!-- Initial Deposit -->
  <circle cx=\"100\" cy=\"200\" r=\"40\" fill=\"#2c2c2c\" stroke=\"#4caf50\" stroke-width=\"3\"/>
  <text x=\"75\" y=\"205\" font-family=\"monospace\" font-size=\"13\" fill=\"#4caf50\" font-weight=\"bold\">₹2.5Cr</text>
  <text x=\"60\" y=\"270\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">Initial Deposit</text>
  
  <!-- Mixer 1 -->
  <rect x=\"220\" y=\"170\" width=\"100\" height=\"60\" fill=\"#2c2c2c\" stroke=\"#ff9800\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"235\" y=\"205\" font-family=\"monospace\" font-size=\"12\" fill=\"#ff9800\">ChipMixer</text>
  
  <!-- Mixer 2 -->
  <rect x=\"380\" y=\"170\" width=\"100\" height=\"60\" fill=\"#2c2c2c\" stroke=\"#ff9800\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"395\" y=\"205\" font-family=\"monospace\" font-size=\"12\" fill=\"#ff9800\">CoinJoin</text>
  
  <!-- Mixer 3 -->
  <rect x=\"540\" y=\"170\" width=\"110\" height=\"60\" fill=\"#2c2c2c\" stroke=\"#ff9800\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"550\" y=\"205\" font-family=\"monospace\" font-size=\"12\" fill=\"#ff9800\">Tornado</text>
  
  <!-- Final Split -->
  <circle cx=\"730\" cy=\"120\" r=\"25\" fill=\"#2c2c2c\" stroke=\"#f44336\" stroke-width=\"2\"/>
  <text x=\"720\" y=\"125\" font-family=\"monospace\" font-size=\"11\" fill=\"#f44336\">$5K</text>
  <circle cx=\"730\" cy=\"200\" r=\"25\" fill=\"#2c2c2c\" stroke=\"#f44336\" stroke-width=\"2\"/>
  <text x=\"720\" y=\"205\" font-family=\"monospace\" font-size=\"11\" fill=\"#f44336\">$5K</text>
  <circle cx=\"730\" cy=\"280\" r=\"25\" fill=\"#2c2c2c\" stroke=\"#f44336\" stroke-width=\"2\"/>
  <text x=\"720\" y=\"285\" font-family=\"monospace\" font-size=\"11\" fill=\"#f44336\">$5K</text>
  
  <!-- Arrows -->
  <path d=\"M 140 200 L 220 200\" stroke=\"#4fc3f7\" stroke-width=\"2\" marker-end=\"url(#arrowhead)\"/>
  <path d=\"M 320 200 L 380 200\" stroke=\"#4fc3f7\" stroke-width=\"2\"/>
  <path d=\"M 480 200 L 540 200\" stroke=\"#4fc3f7\" stroke-width=\"2\"/>
  <path d=\"M 650 180 L 705 135\" stroke=\"#4fc3f7\" stroke-width=\"2\"/>
  <path d=\"M 650 200 L 705 200\" stroke=\"#4fc3f7\" stroke-width=\"2\"/>
  <path d=\"M 650 220 L 705 265\" stroke=\"#4fc3f7\" stroke-width=\"2\"/>
  
  <defs>
    <marker id=\"arrowhead\" markerWidth=\"10\" markerHeight=\"7\" refX=\"9\" refY=\"3.5\" orient=\"auto\">
      <polygon points=\"0 0, 10 3.5, 0 7\" fill=\"#4fc3f7\"/>
    </marker>
  </defs>
  
  <!-- Labels -->
  <text x=\"20\" y=\"390\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">Total Hops: 23 wallets</text>
  <text x=\"20\" y=\"410\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">Time: 4.2 hours</text>
  <text x=\"20\" y=\"430\" font-family=\"monospace\" font-size=\"11\" fill=\"#888\">Final Destinations: 47 countries</text>
</svg>
'''
    return base64.b64encode(svg_content.encode()).decode()


def generate_malware_analysis_screenshot():
    \"\"\"Generate a malware analysis screenshot\"\"\"
    svg_content = '''
<svg width=\"700\" height=\"500\" xmlns=\"http://www.w3.org/2000/svg\">
  <rect width=\"700\" height=\"500\" fill=\"#1e1e1e\"/>
  <rect x=\"0\" y=\"0\" width=\"700\" height=\"50\" fill=\"#252526\"/>
  <text x=\"20\" y=\"32\" font-family=\"monospace\" font-size=\"16\" fill=\"#d4d4d4\">Malware Analysis Report - DarkPhoenix.exe</text>
  
  <rect x=\"20\" y=\"70\" width=\"660\" height=\"410\" fill=\"#1e1e1e\" stroke=\"#3c3c3c\" stroke-width=\"1\"/>
  
  <text x=\"40\" y=\"100\" font-family=\"monospace\" font-size=\"13\" fill=\"#4ec9b0\">File Hash (SHA256):</text>
  <text x=\"40\" y=\"120\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</text>
  
  <text x=\"40\" y=\"155\" font-family=\"monospace\" font-size=\"13\" fill=\"#4ec9b0\">Ransomware Family:</text>
  <text x=\"40\" y=\"175\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">DarkPhoenix v2.4 (Variant of BlackCat)</text>
  
  <text x=\"40\" y=\"210\" font-family=\"monospace\" font-size=\"13\" fill=\"#4ec9b0\">Compilation Timestamp:</text>
  <text x=\"40\" y=\"230\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">2026-03-15 14:22:31 UTC+3 (Moscow Time)</text>
  
  <text x=\"40\" y=\"265\" font-family=\"monospace\" font-size=\"13\" fill=\"#4ec9b0\">Encryption:</text>
  <text x=\"40\" y=\"285\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">AES-256-CBC + RSA-4096</text>
  
  <text x=\"40\" y=\"320\" font-family=\"monospace\" font-size=\"13\" fill=\"#4ec9b0\">C2 Servers Detected:</text>
  <text x=\"40\" y=\"340\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">185.220.101.47 (primary)</text>
  <text x=\"40\" y=\"360\" font-family=\"monospace\" font-size=\"11\" fill=\"#ce9178\">198.51.100.23 (backup)</text>
  
  <rect x=\"40\" y=\"385\" width=\"300\" height=\"30\" fill=\"#f44336\" rx=\"4\"/>
  <text x=\"80\" y=\"407\" font-family=\"monospace\" font-size=\"13\" fill=\"white\" font-weight=\"bold\">⚠️ THREAT LEVEL: CRITICAL</text>
  
  <text x=\"40\" y=\"450\" font-family=\"monospace\" font-size=\"11\" fill=\"#858585\">Attribution: 85% confidence → Russian-speaking APT group</text>
</svg>
'''
    return base64.b64encode(svg_content.encode()).decode()


def generate_fake_banking_website_screenshot():
    \"\"\"Generate a fake phishing banking website screenshot\"\"\"
    svg_content = '''
<svg width=\"700\" height=\"500\" xmlns=\"http://www.w3.org/2000/svg\">
  <rect width=\"700\" height=\"500\" fill=\"white\"/>
  
  <!-- Fake browser bar -->
  <rect x=\"0\" y=\"0\" width=\"700\" height=\"40\" fill=\"#e0e0e0\"/>
  <circle cx=\"20\" cy=\"20\" r=\"6\" fill=\"#ff5f56\"/>
  <circle cx=\"40\" cy=\"20\" r=\"6\" fill=\"#ffbd2e\"/>
  <circle cx=\"60\" cy=\"20\" r=\"6\" fill=\"#27c93f\"/>
  <rect x=\"100\" y=\"12\" width=\"500\" height=\"16\" fill=\"white\" rx=\"8\"/>
  <text x=\"110\" y=\"25\" font-family=\"Arial\" font-size=\"12\" fill=\"#d32f2f\">🔓 sbi-secure-verify.xyz</text>
  <text x=\"580\" y=\"25\" font-family=\"Arial\" font-size=\"11\" fill=\"#666\">⚠️ Not Secure</text>
  
  <!-- Fake SBI logo area -->
  <rect x=\"0\" y=\"40\" width=\"700\" height=\"80\" fill=\"#0d47a1\"/>
  <text x=\"250\" y=\"90\" font-family=\"Arial\" font-size=\"32\" fill=\"white\" font-weight=\"bold\">STATE BANK OF INDIA</text>
  
  <!-- Login form -->
  <rect x=\"200\" y=\"160\" width=\"300\" height=\"280\" fill=\"#f5f5f5\" stroke=\"#ccc\" stroke-width=\"2\" rx=\"8\"/>
  <text x=\"280\" y=\"195\" font-family=\"Arial\" font-size=\"20\" fill=\"#333\" font-weight=\"bold\">Account Verification</text>
  
  <text x=\"220\" y=\"230\" font-family=\"Arial\" font-size=\"13\" fill=\"#555\">Customer ID:</text>
  <rect x=\"220\" y=\"240\" width=\"260\" height=\"30\" fill=\"white\" stroke=\"#999\" stroke-width=\"1\" rx=\"4\"/>
  
  <text x=\"220\" y=\"290\" font-family=\"Arial\" font-size=\"13\" fill=\"#555\">Password:</text>
  <rect x=\"220\" y=\"300\" width=\"260\" height=\"30\" fill=\"white\" stroke=\"#999\" stroke-width=\"1\" rx=\"4\"/>
  
  <text x=\"220\" y=\"350\" font-family=\"Arial\" font-size=\"13\" fill=\"#555\">OTP:</text>
  <rect x=\"220\" y=\"360\" width=\"260\" height=\"30\" fill=\"white\" stroke=\"#999\" stroke-width=\"1\" rx=\"4\"/>
  
  <rect x=\"220\" y=\"405\" width=\"260\" height=\"35\" fill=\"#1976d2\" rx=\"4\"/>
  <text x=\"310\" y=\"430\" font-family=\"Arial\" font-size=\"16\" fill=\"white\" font-weight=\"bold\">Submit</text>
  
  <!-- Warning overlay -->
  <rect x=\"150\" y=\"460\" width=\"400\" height=\"30\" fill=\"#f44336\" opacity=\"0.9\" rx=\"4\"/>
  <text x=\"195\" y=\"482\" font-family=\"Arial\" font-size=\"13\" fill=\"white\" font-weight=\"bold\">⚠️ PHISHING SITE - DO NOT ENTER DETAILS</text>
</svg>
'''
    return base64.b64encode(svg_content.encode()).decode()


# ============================================================================
# Visual Evidence Database
# ============================================================================

VISUAL_EVIDENCE_DB = {
    \"phishing_email_screenshot\": {
        \"type\": \"screenshot\",
        \"format\": \"image/svg+xml;base64\",
        \"data\": generate_phishing_email_screenshot(),
        \"description\": \"Screenshot of phishing email impersonating State Bank\",
        \"metadata\": {
            \"sender\": \"security@statebank-alert.com (spoofed)\",
            \"subject\": \"URGENT: Account Security Update\",
            \"red_flags\": [\"Suspicious link\", \"Urgency tactics\", \"Domain mismatch\"]
        }
    },
    
    \"fake_banking_website\": {
        \"type\": \"screenshot\",
        \"format\": \"image/svg+xml;base64\",
        \"data\": generate_fake_banking_website_screenshot(),
        \"description\": \"Fake banking website used for credential theft\",
        \"metadata\": {
            \"domain\": \"sbi-secure-verify.xyz\",
            \"red_flags\": [\"Insecure HTTP\", \"Suspicious domain\", \"Credential harvesting form\"]
        }
    },
    
    \"network_traffic_diagram\": {
        \"type\": \"diagram\",
        \"format\": \"image/svg+xml;base64\",
        \"data\": generate_network_traffic_diagram(),
        \"description\": \"Network traffic analysis showing C2 server communication\",
        \"metadata\": {
            \"victim_ip\": \"192.168.1.105\",
            \"c2_servers\": [\"185.220.101.47\", \"198.51.100.23\"],
            \"protocol\": \"HTTPS:443 (Encrypted)\"
        }
    },
    
    \"blockchain_flow\": {
        \"type\": \"diagram\",
        \"format\": \"image/svg+xml;base64\",
        \"data\": generate_blockchain_flow_diagram(),
        \"description\": \"Blockchain transaction flow showing money laundering pattern\",
        \"metadata\": {
            \"initial_amount\": \"₹2.5 Crore\",
            \"mixers_used\": [\"ChipMixer\", \"CoinJoin\", \"Tornado Cash\"],
            \"total_hops\": 23,
            \"final_destinations\": 47
        }
    },
    
    \"malware_analysis\": {
        \"type\": \"screenshot\",
        \"format\": \"image/svg+xml;base64\",
        \"data\": generate_malware_analysis_screenshot(),
        \"description\": \"Malware analysis report for ransomware sample\",
        \"metadata\": {
            \"family\": \"DarkPhoenix v2.4\",
            \"encryption\": \"AES-256 + RSA-4096\",
            \"attribution\": \"Russian-speaking APT group (85% confidence)\"
        }
    }
}


def get_visual_evidence(evidence_type: str) -> dict:
    \"\"\"Retrieve visual evidence by type\"\"\"
    return VISUAL_EVIDENCE_DB.get(evidence_type, {
        \"type\": \"error\",
        \"data\": None,
        \"description\": f\"Visual evidence type '{evidence_type}' not found\"
    })


def get_all_visual_evidence_types() -> list:
    \"\"\"Get list of all available visual evidence types\"\"\"
    return list(VISUAL_EVIDENCE_DB.keys())
"
