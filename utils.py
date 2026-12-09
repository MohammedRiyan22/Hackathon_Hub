import re
from datetime import date


def validate_required(value):
    return bool(str(value or "").strip())


def validate_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", str(email or "").strip()))


def validate_phone(phone):
    phone = str(phone or "").strip()
    return not phone or bool(re.fullmatch(r"\+?[0-9]{10,15}", phone))


def validate_url(url):
    url = str(url or "").strip()
    return not url or bool(re.match(r"^https?://\S+$", url, re.IGNORECASE))


def validate_dates(start_date, deadline):
    return deadline >= start_date


def clean_text(value):
    return str(value or "").strip()
