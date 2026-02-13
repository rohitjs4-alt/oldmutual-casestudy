#!/usr/bin/env python3
"""
Terraform Plan Validator for Old Mutual Case Study
Only allows creates and tag updates (GitCommitHash only)
"""

import json
import sys
from typing import Dict, Any, Set


def load_plan(file_path: str) -> Dict[str, Any]:
    """Load Terraform plan JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"ERROR: File not found: {file_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON: {e}")
        sys.exit(1)


def validate_plan(plan: Dict[str, Any]) -> bool:
    """
    Validate plan against Old Mutual rules:
    1. Only 'create' or 'update' actions allowed
    2. Updates must ONLY modify tags.GitCommitHash
    """
    resource_changes = plan.get('resource_changes', [])
    
    if not resource_changes:
        print("✅ SAFE: No changes in plan")
        return True
    
    all_safe = True
    
    for resource in resource_changes:
        address = resource.get('address', 'unknown')
        change = resource.get('change', {})
        actions = change.get('actions', [])
        
        # Rule 1: Check for delete or replace actions
        if 'delete' in actions:
            print(f"❌ BLOCKED: Resource '{address}' has DELETE action")
            print(f"   Actions: {actions}")
            print(f"   Action required: Remove deletion or use terraform state rm")
            all_safe = False
            continue
        
        # Handle no-op (no changes)
        if actions == ['no-op']:
            print(f"✅ ALLOWED: NO-OP - {address}")
            continue
        
        # Rule 2: Allow 'create'
        if actions == ['create']:
            print(f"✅ ALLOWED: CREATE - {address}")
            continue
        
        # Rule 3: Check 'update' actions
        elif 'update' in actions:
            # Check what's being updated
            before = change.get('before', {}) or {}
            after = change.get('after', {}) or {}
            
            # Check if only tags.GitCommitHash is changing
            if not is_only_git_commit_hash_change(before, after, address):
                all_safe = False
            else:
                print(f"✅ ALLOWED: UPDATE (tags.GitCommitHash only) - {address}")
        
        else:
            print(f"❌ BLOCKED: Resource '{address}' has unsupported actions: {actions}")
            print(f"   Action required: Only 'create' and 'update' (tags) are allowed")
            all_safe = False
    
    return all_safe


def is_only_git_commit_hash_change(before: Dict, after: Dict, address: str) -> bool:
    """
    Check if the only change is to tags.GitCommitHash.
    Returns True if safe, False otherwise.
    """
    # Handle None values
    before = before or {}
    after = after or {}
    
    # Get all keys that differ between before and after
    all_keys = set(before.keys()) | set(after.keys())
    
    changed_keys = []
    for key in all_keys:
        before_val = before.get(key)
        after_val = after.get(key)
        
        if before_val != after_val:
            changed_keys.append(key)
    
    # If no changes detected
    if not changed_keys:
        return True
    
    # If only 'tags' changed, check deeper
    if set(changed_keys) == {'tags'}:
        before_tags = before.get('tags', {}) or {}
        after_tags = after.get('tags', {}) or {}
        
        # Check which tags changed
        all_tag_keys = set(before_tags.keys()) | set(after_tags.keys())
        changed_tags = []
        
        for tag_key in all_tag_keys:
            if before_tags.get(tag_key) != after_tags.get(tag_key):
                changed_tags.append(tag_key)
        
        # Only allow GitCommitHash changes
        if set(changed_tags) == {'GitCommitHash'}:
            return True
        elif not changed_tags:
            # Tags object exists but no actual tag values changed
            return True
        else:
            print(f"❌ BLOCKED: Resource '{address}' modifies tags other than GitCommitHash")
            print(f"   Changed tags: {changed_tags}")
            print(f"   Action required: Only GitCommitHash tag updates are allowed")
            return False
    
    else:
        # Other attributes changed
        print(f"❌ BLOCKED: Resource '{address}' modifies attributes: {changed_keys}")
        print(f"   Action required: Only tags.GitCommitHash can be modified")
        return False


def main():
    """Main entry point."""
    if len(sys.argv) != 2:
        print("Usage: python3 script.py <tfplan.json>")
        print("\nExample:")
        print("  terraform show -json tfplan.binary > tfplan.json")
        print("  python3 script.py tfplan.json")
        sys.exit(1)
    
    plan_file = sys.argv[1]
    
    print("=" * 70)
    print("Old Mutual Terraform Plan Validator")
    print("=" * 70)
    print(f"Analyzing: {plan_file}\n")
    
    plan = load_plan(plan_file)
    is_safe = validate_plan(plan)
    
    print("\n" + "=" * 70)
    if is_safe:
        print("✅ VALIDATION PASSED: Plan can proceed")
        print("=" * 70)
        sys.exit(0)
    else:
        print("❌ VALIDATION FAILED: Plan cannot proceed")
        print("=" * 70)
        sys.exit(1)


if __name__ == '__main__':
    main()
