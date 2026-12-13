"""Check a proposed catalogue label against supplied public preservation evidence."""
import hashlib
import re

DESCRIPTION = (
    "Check public catalogue evidence for a proposed status. Optionally compare exact "
    "UTF-8 text with a recorded SHA-256. Omit protected material and binary files."
)
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["location", "rights_basis", "status"],
    "properties": {
        "location": {"type": "string", "enum": ["local", "external"]},
        "rights_basis": {"type": "string", "enum": [
            "open-licence", "owned-original", "permission-recorded", "link-only"]},
        "status": {"type": "string", "enum": [
            "reference", "working-draft", "integrity-checked", "reviewed"]},
        "sha256": {"type": "string", "minLength": 64, "maxLength": 64},
        "text": {"type": "string", "maxLength": 8192,
                 "description": "Exact public text including any final newline."},
        "verification_note": {"type": "string", "maxLength": 4000},
    },
}
EXAMPLE = {
    "location": "local", "rights_basis": "owned-original", "status": "reviewed",
    "text": "abc", "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
}


def analyse(data: dict) -> dict:
    local = data["location"] == "local"
    claimed = data["status"]
    digest = data.get("sha256")
    if digest is not None and not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Use a 64-character lowercase hexadecimal SHA-256.")
    issues = []
    if local and data["rights_basis"] == "link-only":
        issues.append("Keep an external reference or document a basis for retaining the copy.")
    if not digest and (local or claimed in {"integrity-checked", "reviewed"}):
        issues.append("Record a digest measured from the actual source bytes.")
    if claimed == "reviewed" and not data.get("verification_note", "").strip():
        issues.append("Record who or what reviewed the material, method, findings and limits.")
    measured = None
    comparison = "unmeasured"
    if "text" in data:
        measured = hashlib.sha256(data["text"].encode("utf-8")).hexdigest()
        if digest is None:
            comparison = "no_baseline"
        elif digest == measured:
            comparison = "match"
        else:
            comparison = "mismatch"
            issues.append("Compare versions, encoding and line endings before changing the record.")
    return {"supplied_text_sha256": measured, "comparison": comparison, "issues": issues,
            "next": issues[0] if issues else "Run scripts/validate_library.py on the full catalogue.",
            "scope": "Only supplied text was measured. File identity, current remote bytes, "
                     "rights and substantive review remain separate checks."}
