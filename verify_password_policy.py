def verify_password_policy(records):
    results = []
    for user in records:
        if user["failed_attempts"] >= 5:
            status = "Locked"
        elif len(user["new_password"]) < 12:
            status = "Weak Password"
        elif user["new_password"] in user["previous_passwords"]:
            status = "Reused Password"
        else:
            status = "Approved"
        results.append((user["username"], status))
    return results


if __name__ == "__main__":
    sample_records = [
        {
            "username": "duha_user",
            "failed_attempts": 0,
            "new_password": "StrongPass2026!",
            "previous_passwords": ["OldPass2025!", "UserPass2024!"],
        },
        {
            "username": "user_locked",
            "failed_attempts": 5,
            "new_password": "Pass12345!@#",
            "previous_passwords": [],
        },
    ]
    print(verify_password_policy(sample_records))
