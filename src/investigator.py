import ollama
import os
from parser import load_security_alerts

# Global Threat Intel Mapping Table (Kept outside function for clean lookups)
MITRE_ATTACK_MAP = {
    "ALT-1001": {"ID": "T1071.001", "Name": "Command and Control: Web Protocols (TOR)"},
    "ALT-1002": {"ID": "T1110", "Name": "Credential Access: Brute Force"},
    "ALT-1003": {"ID": "T1036", "Name": "Defense Evasion: Masquerading (svch0st)"},
    "ALT-1004": {"ID": "T1041", "Name": "Exfiltration: Exfiltration Over C2 Channel"},
    "ALT-1005": {"ID": "T1547.001", "Name": "Persistence: Boot or Logon Autostart Execution (Registry)"}
}

def analyze_alert(alert_data):
    """
    Sends a single security alert to Llama 3.2 with strict custom rules 
    instructing it to act like an expert Level 2 SOC Analyst.
    """
    # 1. Grab the alert ID to fetch MITRE matrix mapping info
    alert_id = alert_data.get("alert_id")
    mitre_info = MITRE_ATTACK_MAP.get(alert_id, {"ID": "Unknown", "Name": "Unknown"})
    
    # 2. Build our dynamic context-aware prompt matrix
    prompt = f"""
    You are an expert Tier-2 Security Operations Center (SOC) Analyst. 
    Analyze the following security alert using the provided Threat Intelligence data.
    
    RAW ALERT DATA:
    {alert_data}
    
    THREAT INTEL (From Script Mapping):
    * Framework ID: {mitre_info['ID']}
    * Technique Name: {mitre_info['Name']}
    
    ⚠️ IMPORTANT FALLBACK RULE: 
    If the Framework ID above is "Unknown", analyze the raw alert 'description' text 
    and use your own internal cybersecurity training to identify the likely attack pattern 
    and guess the closest matching MITRE ATT&CK ID.
    
    Your response MUST follow this exact format strictly:
    
    ### 🚨 THREAT ANALYSIS REPORT
    * **MITRE Context**: {mitre_info['ID']} - {mitre_info['Name']}
    * **Analyst Summary**: (Explain what this alert means in plain, non-technical language in 2 sentences)
    * **Impact Assessment**: (What happens if this attack succeeds? What is compromised?)
    * **Next Investigation Steps**: (List 2 quick things an analyst should check next on the network)
    """
    
    try:
        # Call your local Ollama service
        response = ollama.chat(
            model="llama3.2",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']
    except Exception as e:
        return f"❌ Error communicating with local AI model: {e}"

if __name__ == "__main__":
    # Test our engine using the data folder we validated on Day 1
    data_path = os.path.join("..", "data", "alerts.json")
    alerts = load_security_alerts(data_path)
    
    if alerts:
        print("\n🤖 Initiating AI Threat Investigation on Alert #1 (ALT-1001)...")
        # Analyze the very first alert (ALT-1001 - TOR connection)
        ai_analysis = analyze_alert(alerts[0])
        print("\n" + ai_analysis)