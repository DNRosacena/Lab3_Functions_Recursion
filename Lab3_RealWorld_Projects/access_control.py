# Access Control

STUDENT_ID = "TUPM-25-0844"
SEED_NUM = int(STUDENT_ID[-1])
FAVORITE_ARTIST = "THE RIDLEYS"

CONTROL_NUM = max(1, SEED_NUM)
threshold = CONTROL_NUM * 5


def compute_access_level(control):
    access_level = (CONTROL_NUM * control) + len(FAVORITE_ARTIST)
    return access_level

def validate_access(func):
    def wrapper(control):
        print("Authorization Started")
        level = compute_access_level(control)
        if level >= threshold:
            print("ACCESS GRANTED")
            return func(control)
        else:
            print("ACCESS DENIED")
            return None
    return wrapper


def audit_log(func):
    def wrapper(control):
        print(f"[AUDIT] Control: {control}")
        result = func(control)
        print(f"[AUDIT] Result: {result}")
        print("Authorization Completed\n")
        return result
    return wrapper