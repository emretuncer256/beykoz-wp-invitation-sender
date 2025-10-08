import math


default_template = {
    'message': """Merhaba {name},

Yapay Zeka Kulübümüze hoş geldin! Ben kulüp başkanı Emre Tuncer. Seni kulübümüzde görmekten mutluluk duyuyorum. Aşağıdaki linkten WhatsApp topluluğumuza katılabilirsin:

{link}

Herhangi bir sorun olduğunda bana ulaşabilirsin.
Tekrar hoş geldin, yakında görüşmek üzere!

Sevgilerle,
Emre""",
    'link': 'https://chat.whatsapp.com/XXXXXXXXXXXX',
}


def normalize_tr_phone(value: object) -> str | None:
    """Normalize various TR phone inputs to E.164 format 90XXXXXXXXXX.

    Accepts ints, floats, strings with punctuation/spaces, and NaN/None.
    Returns None if cannot be normalized to a 10-digit national number.
    """
    if value is None:
        return None
    # Handle pandas NaN / numpy NaN
    try:
        if isinstance(value, float) and math.isnan(value):
            return None
    except Exception:
        pass

    text = str(value)
    # Remove everything except digits
    digits = ''.join(ch for ch in text if ch.isdigit())

    # Strip common Turkish prefixes to get 10-digit national number
    if digits.startswith('0090'):
        digits = digits[4:]
    elif digits.startswith('90') and len(digits) > 10:
        digits = digits[2:]
    elif digits.startswith('0') and len(digits) > 10:
        digits = digits[1:]

    # Ensure we have exactly 10 digits now
    if len(digits) == 10:
        return '90' + digits

    # If still 11 and starts with 0, trim leading 0
    if len(digits) == 11 and digits.startswith('0'):
        return '90' + digits[1:]

    # If 12 and starts with 90, trim 90
    if len(digits) == 12 and digits.startswith('90'):
        return '90' + digits[2:]

    # If 13 and starts with 0090, trim 0090
    if len(digits) == 13 and digits.startswith('0090'):
        return '90' + digits[4:]

    return None
