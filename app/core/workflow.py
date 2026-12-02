import json

DEFAULT_WORKFLOWS = [
    {
        "name": "Weekly business performance review",
        "steps": ["Profile data quality", "Calculate KPI summary", "Identify trends", "Detect anomalies", "Generate executive briefing"],
    },
    {
        "name": "Customer issue investigation",
        "steps": ["Identify issue metric", "Detect anomalies", "Segment affected customers", "Analyze root causes", "Recommend actions"],
    },
]

def save_workflow(name, steps, workflows):
    workflows.append({"name": name, "steps": steps})
    return workflows

def export_workflows(workflows):
    return json.dumps(workflows, indent=2)
