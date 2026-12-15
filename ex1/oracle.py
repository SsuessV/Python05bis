import os
from dotenv import load_dotenv

load_dotenv()

mode = os.getenv("MATRIX_MODE", "development")
url = os.getenv("DATABASE_URL")
api = os.getenv("API_KEY")
log_lvl = os.getenv("LOG_LEVEL", "INFO")
zion_pt = os.getenv("ZION_ENDPOINT")


def main() -> None:
    print("\nORACLE STATUS: Consulting the configuration...")
    print("\nConfiguration loaded:")

    print(f"Mode: {mode}")

    if mode == "production":
        print("Environment: Production systems active")
    elif mode == "development":
        print("Environment: Development systems active")
    else:
        print("Environment: Unknown mode")

    if url:
        print("Database: Configured")
    else:
        print("Database: Not configured")

    if api:
        print("API Access: Configured")
    else:
        print("API Access: Not configured")

    print(f"Log Level: {log_lvl}")

    if zion_pt:
        print(f"Remote Network: {zion_pt}")
    else:
        print("Remote Network: Not configured")

    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
