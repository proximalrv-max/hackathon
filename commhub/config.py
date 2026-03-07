# ----------------------------------------------------------------------
# Central configuration – edit to match your environment / data sources
# ----------------------------------------------------------------------

# Simple lookup tables for sender classification (can be replaced by ML)
SENDER_KEYWORDS = {
    "tenant": ["tenant", "resident", "renter", "apartment"],
    "landlord": ["landlord", "owner", "property owner"],
    "contractor": ["contractor", "maintenance", "repair", "handyman"],
    "prospect": ["prospect", "interested", "looking", "inquire"]
}

# Urgency cues – higher weight = more urgent
URGENCY_KEYWORDS = {
    "high": ["urgent", "immediately", "asap", "emergency", "leak", "fire"],
    "medium": ["soon", "quickly", "prompt", "schedule"],
    "low": ["later", "whenever", "no rush"]
}

# Action templates (feel free to customise)
ACTION_TEMPLATES = {
    "tenant": "Contact tenant {name} about {topic}.",
    "landlord": "Notify landlord {name} regarding {topic}.",
    "contractor": "Assign contractor {name} to handle {topic}.",
    "prospect": "Reply to prospect {name} with requested info."
}