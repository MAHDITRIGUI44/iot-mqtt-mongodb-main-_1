# handler.py
import json
import logging
from datetime import datetime, timezone
from db import save_sensor_data
from devices_config import SUPPORTED_FIELDS
from utils import generate_device_id

def handle_sensor_data(msg):
    try:
        data = json.loads(msg.payload.decode())

        # Ensure core fields
        device_id = data.get("device_id", generate_device_id())
        data["device_id"] = device_id
        data["timestamp"] = datetime.now(timezone.utc)

        # 👉 Drop if any sensor value is -1
        invalid_fields = []
        for field in SUPPORTED_FIELDS:
            v = data.get(field)
            if isinstance(v, (int, float)) and v == -1:
                invalid_fields.append(field)

        if invalid_fields:
            logging.warning(
                "🚫 Dropped message (invalid sensor value -1) | device=%s | invalid_fields=%s | raw=%s",
                device_id, ",".join(invalid_fields), data
            )
            return  # ❌ Do NOT insert into MongoDB

        # Optional: normalize missing fields
        for field in SUPPORTED_FIELDS:
            data.setdefault(field, None)

        # Insert only valid payloads
        save_sensor_data(data)
        logging.info("📥 Inserted to MongoDB: %s", data)

    except Exception as e:
        logging.error("❌ Error processing message: %s", e)
