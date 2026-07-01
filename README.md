# 🤖 Local AI-Powered SOC Analyst Assistant

An automated, local Incident Response and threat intelligence triage pipeline. This system ingests raw SIEM logs (JSON format), programmatically maps threats to the **MITRE ATT&CK Matrix**, prioritizes them based on danger scores, and leverages a local offline **Llama 3.2 LLM** to generate actionable Tier-2 analyst incident reports within seconds.

---

## 🏗️ Architecture & Decoupled Design

This project purposefully utilizes a decoupled, lightweight architecture. Instead of binding the application to a heavy, resource-intensive deployment of Wazuh or ELK, the system processes standardized JSON alerts. This allows the AI Assistant to sit cleanly on top of **any** enterprise SIEM platform by simply modifying the data ingestion layer.

* **Inference Engine:** Ollama running Llama 3.2 (3B) completely offline (Data Privacy Compliant).
* **Ingestion Layer:** Custom Python parsing engine (`src/parser.py`).
* **Enrichment Engine:** Local threat intelligence lookup with Heuristic Zero-Day Fallback Rules (`src/investigator.py`).
* **Automation Layer:** Priority Scoring & Triage loop writing Markdown files (`src/automation.py`).

---

## 🎯 Threat Detection Profiles Covered

The system currently triages 5 distinct core security attack vectors:
1. **Command and Control (C2):** Outbound unauthorized TOR network exit-node traffic (MITRE T1071.001).
2. **Credential Access:** RDP Brute-Force authentication bypass discovery (MITRE T1110).
3. **Defense Evasion:** Process Masquerading via malicious temporary bin paths (MITRE T1036).
4. **Data Exfiltration:** High-volume anomalous outbound network payloads (MITRE T1041).
5. **Persistence:** Unauthorized Registry Run-Key configuration writes (MITRE T1547.001).

---

## 📊 Ingestion Data Contract (JSON Schema)

The framework expects log streams to align with standard SIEM alert structures. Example from `data/alerts.json`:

```json
{
  "alert_id": "ALT-1002",
  "timestamp": "2026-07-01T08:22:11Z",
  "event_source": "Windows Active Directory",
  "src_ip": "203.0.113.88",
  "dest_ip": "10.0.0.4",
  "dest_port": 3389,
  "description": "145 failed RDP login attempts followed by a successful login",
  "user": "jsmith"
}
When an incident is triaged, an individual file is compiled under the /incident_reports/ directory. Here is an actual snapshot of the output for ALT-1001:
### 🚨 THREAT ANALYSIS REPORT
* **MITRE Context**: T1071.001 - Command and Control: Web Protocols (TOR)
* **Analyst Summary**: This alert indicates that an internal host attempted an outbound connection to a known TOR exit node, suggesting malicious activity using Tor channels for command and control.
* **Impact Assessment**: If successful, this can allow external threat actors to establish secure, encrypted reverse shells or exfiltrate sensitive data completely bypassing traditional network firewalls.
* **Next Investigation Steps**:
  1. Correlate destination IP `185.220.101.5` against active public threat feeds.
  2. Pull process execution history on the source endpoint to find the process initiating the outbound socket request.
  🚀 How to Run the Pipeline
Prerequisites
Ensure Python 3.10+ is installed on your host system.

Download and run Ollama locally. Ensure the engine is running in the background and download the model:

Bash
ollama run llama3.2
Installation & Execution
Open your terminal inside the project root directory and create/activate your virtual environment:

Bash
python -m venv venv
Navigate into the source code directory:

Bash
cd src
Execute the automated bulk triage script:

Bash
python automation.py
Check the root project directory for a newly created /incident_reports/ folder containing the live outputs.
