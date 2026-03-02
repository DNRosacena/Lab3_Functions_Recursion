# ==============================
# Access Control
# ==============================

from access_control import validate_access, audit_log

@audit_log
@validate_access
def secure_area(control):
    return f"Secure Area Accessed with control {control}"


if __name__ == "__main__":
    secure_area(2)

# ==============================
# Streaming Media Analytics Engine
# ==============================

from media_engine import run_stream, CONTROL_NUM, FAVORITE_ARTIST

limit = CONTROL_NUM + len(FAVORITE_ARTIST)

total, count = run_stream(limit)

print("Total Plays:", total)
print("Number of Records Processed:", count)