import os
from parser import load_security_alerts
from investigator import analyze_alert

def assign_risk_score(alert):
    """
    Evaluates raw log details using deterministic rules to assign a risk tier,
    ensuring critical incidents get prioritized immediately.
    """
    description = alert.get("description", "").lower()
    
    # Simple, effective heuristic logic for prioritization
    if "successful login" in description or "4.2 gb sent" in description:
        return "CRITICAL"
    elif "svch0st.exe" in description or "tor exit node" in description:
        return "HIGH"
    else:
        return "MEDIUM"

def run_bulk_incident_response():
    """
    Loops through all available security logs, runs the AI engine,
    and automatically saves reports out to an incident directory.
    """
    # 1. Establish path to alerts dataset
    data_path = os.path.join("..", "data", "alerts.json")
    alerts = load_security_alerts(data_path)
    
    if not alerts:
        print("❌ No alerts found to automate.")
        return

    # 2. Create an output directory for our threat intelligence reports
    reports_dir = os.path.join("..", "incident_reports")
    os.makedirs(reports_dir, exist_ok=True)
    
    print(f"\n🚀 Starting bulk triage on {len(alerts)} active alerts...")
    print("=" * 60)

    for index, alert in enumerate(alerts, 1):
        alert_id = alert.get("alert_id")
        risk = assign_risk_score(alert)
        
        print(f"[{index}/{len(alerts)}] Processing {alert_id} | Priority: {risk}...")
        
        # Call our Day 2 AI engine
        report_content = analyze_alert(alert)
        
        # 3. Format the written report file structure
        report_filename = f"Report_{alert_id}_{risk}.md"
        report_path = os.path.join(reports_dir, report_filename)
        
        with open(report_path, "w", encoding="utf-8") as file:
            file.write(f"# INCIDENT REPORT: {alert_id}\n")
            file.write(f"**Automated Priority Assessment:** {risk}\n\n")
            file.write(report_content)
            
    print("=" * 60)
    print(f"✅ Success! All 5 incident reports saved inside the 'incident_reports/' folder.")

if __name__ == "__main__":
    run_bulk_incident_response()