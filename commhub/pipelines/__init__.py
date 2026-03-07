# Export pipeline functions for easy import
from .ingest import ingest_messages
from .thread import group_by_thread
from .sender import enrich_sender
from .urgency import enrich_urgency
from .recommendation import add_recommendation