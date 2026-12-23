import json
import os


def display(label, value):
    print(f"{label}: {json.dumps(value)}")


event_name = os.environ["GITHUB_EVENT_NAME"]
event_path = os.environ["GITHUB_EVENT_PATH"]

with open(event_path, encoding="utf-8") as file:
    payload = json.load(file)

print("===== Execution Metadata =====")

display("Event", event_name)
display("Repository", os.getenv("GITHUB_REPOSITORY"))
display("Reference", os.getenv("GITHUB_REF"))
display("Reference name", os.getenv("GITHUB_REF_NAME"))
display("Reference type", os.getenv("GITHUB_REF_TYPE"))
display("Commit SHA", os.getenv("GITHUB_SHA"))
display("Actor", os.getenv("GITHUB_ACTOR"))
display("Run ID", os.getenv("GITHUB_RUN_ID"))
display("Run attempt", os.getenv("GITHUB_RUN_ATTEMPT"))

print("\n===== Event Payload =====")

if event_name == "push":
    display("Previous commit", payload.get("before"))
    display("New commit", payload.get("after"))
    display("Forced push", payload.get("forced"))

elif event_name == "pull_request":
    pr = payload.get("pull_request") or {}

    display("Activity", payload.get("action"))
    display("PR number", payload.get("number"))
    display("Merged", pr.get("merged"))
    display("Head branch", pr.get("head", {}).get("ref"))
    display("Base branch", pr.get("base", {}).get("ref"))

elif event_name == "workflow_dispatch":
    inputs = payload.get("inputs") or {}

    display("Validation mode", inputs.get("validation_mode"))
    display("Show metadata", inputs.get("show_metadata"))

elif event_name == "schedule":
    display("Cron schedule", payload.get("schedule"))

else:
    print("No event-specific inspection configured.")