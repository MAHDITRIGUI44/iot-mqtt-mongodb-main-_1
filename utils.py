import uuid

def generate_device_id():
    """Generates a fallback unique device ID."""
    return f"device-{uuid.uuid4().hex[:8]}"


