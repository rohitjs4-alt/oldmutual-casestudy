# Terraform Plan Validator

## Overview
This script validates Terraform plan JSON files against Old Mutual's infrastructure change policies.

## Rules Enforced
1. ✅ **ALLOW**: `create` actions - Creating new resources
2. ✅ **ALLOW**: `update` actions - ONLY if modifying `tags.GitCommitHash`
3. ❌ **BLOCK**: `delete` actions - No resource deletions allowed
4. ❌ **BLOCK**: Any other modifications beyond GitCommitHash tag

## Usage

### Prerequisites
- Python 3.6 or higher
- Terraform plan converted to JSON format

### Convert Terraform Plan to JSON
```bash
# Create a Terraform plan
terraform plan -out=tfplan.binary

# Convert to JSON
terraform show -json tfplan.binary > tfplan.json
```

### Run the Validator
```bash
python3 script.py tfplan.json
```

### Example Output

**PASS Example:**
```
======================================================================
Old Mutual Terraform Plan Validator
======================================================================
Analyzing: tfplan.json

✅ ALLOWED: CREATE - aws_instance.web_server
✅ ALLOWED: UPDATE (tags.GitCommitHash only) - aws_s3_bucket.data

======================================================================
✅ VALIDATION PASSED: Plan can proceed
======================================================================
```

**FAIL Example:**
```
======================================================================
Old Mutual Terraform Plan Validator
======================================================================
Analyzing: tfplan.json

❌ BLOCKED: Resource 'aws_instance.database' has DELETE action
   Actions: ['delete']
   Action required: Remove deletion or use terraform state rm

❌ BLOCKED: Resource 'aws_s3_bucket.logs' modifies tags other than GitCommitHash
   Changed tags: ['Environment', 'GitCommitHash']
   Action required: Only GitCommitHash tag updates are allowed

======================================================================
❌ VALIDATION FAILED: Plan cannot proceed
======================================================================
```

## Exit Codes
- `0` - Validation passed, safe to apply
- `1` - Validation failed or error occurred

## Testing
Place test `.tfplan.json` files in this directory and run:
```bash
for file in *.tfplan.json; do
    echo "Testing $file"
    python3 script.py "$file"
    echo ""
done
```

## Language
Written in Python 3 with no external dependencies (uses only standard library).
