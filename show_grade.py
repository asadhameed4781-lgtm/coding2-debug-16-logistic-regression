"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "31edb8b91b0a672c56bf79804224a049"
GRADE_HASH = "ca7908544084be27a8fe2c14199c557ce9641531d952274443a735a92099a73e"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
