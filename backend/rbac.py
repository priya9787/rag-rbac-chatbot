ROLE_ACCESS = {
    "finance": ["finance"],
    "marketing": ["marketing"],
    "hr": ["hr"],
    "engineering": ["engineering"],
    "employee": ["general"],
    "c_level": ["finance", "marketing", "hr", "engineering", "general"]
}


def get_allowed_departments(role):
    return ROLE_ACCESS.get(role, [])