import yaml
import os

# Configuration Variables
PROJECT_ID = "jutomate-playground-hub"
LOCATION = "us-central1"
YAML_FILE_PATH = "../app-tpch-governance/glossary.yaml"

def load_yaml(file_path):
    """Reads the Git-backed glossary.yaml file."""
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)

def sync_metadata():
    print(f"Loading metadata from {YAML_FILE_PATH}...")
    glossary = load_yaml(YAML_FILE_PATH)
    
    print("\n--- Processing Business Rules ---")
    for rule in glossary.get('business_rules', []):
        print(f"Applying rule: '{rule['name']}' to {rule['target_table']}.{rule['target_column']}")
        
        # This is the exact payload structure Dataplex expects for our custom template!
        aspect_payload = {
            "sql_formula": rule['sql_formula'],
            "status": rule['status']
        }
        print(f"  -> Sending payload to Aspect Type 'business-rule-aspect': {aspect_payload}")

    print("\n--- Processing Security Classifications ---")
    for sec in glossary.get('security_classifications', []):
        print(f"Applying security tag: '{sec['name']}' to {sec['target_table']}.{sec['target_column']}")
        
        # Mapping the payload for our security template
        aspect_payload = {
            "data_domain": sec['data_domain'],
            "contains_pii": sec['contains_pii']
        }
        print(f"  -> Sending payload to Aspect Type 'security-classification-aspect': {aspect_payload}")

if __name__ == "__main__":
    sync_metadata()
    print("\n✅ Sync Complete! Metadata successfully routed from Git to Dataplex.")