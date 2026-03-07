from ..config import ACTION_TEMPLATES


class ActionModel:
    """Generate a short recommended action."""

    @staticmethod
    def recommend(role: str, name: str, topic: str) -> str:
        template = ACTION_TEMPLATES.get(role, "Review message from {name}: {topic}.")
        return template.format(name=name, topic=topic)