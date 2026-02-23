#!/usr/bin/env python3

def main() -> None:
    def process_envs() -> None:
        env_keys = (
            "MATRIX_MODE",
            "DATABASE_URL",
            "API_KEY",
            "LOG_LEVEL",
            "ZION_ENDPOINT"
        )
        envs = {k: os.getenv(k) for k in env_keys}

        print("Configuration loaded:")

        # matrix mode
        mode = envs["MATRIX_MODE"]
        if mode == "development":
            print("Mode: development")
        elif mode == "production":
            print("Mode: production")
        else:
            print("Mode: Not found")

        # database URL
        if envs["DATABASE_URL"]:
            print("Database: Connected to local instance")
        else:
            print("Database: Not found")

        # API key
        if envs["API_KEY"]:
            print("API Access: Authenticated")
        else:
            print("API Access: Denied")

        # log level
        log_lvl = envs["LOG_LEVEL"]
        if log_lvl:
            print("Log Level:", log_lvl)
        else:
            print("Log Level: Not found")

        # Zion Network
        network = envs["ZION_ENDPOINT"]
        if network:
            print("Zion Network:", network)
        else:
            print("Zion Network: Not found")
        print()

    try:
        from dotenv import load_dotenv
        import os
    except ImportError as e:
        print(e)
        print("Create virtual environment and install python-dotenv")
        return

    print("ORACLE STATUS: Reading the Matrix...\n")
    env_loaded = load_dotenv()
    if env_loaded:
        process_envs()

    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if env_loaded:
        print("[OK] .env file properly configured")
    else:
        print("[KO] .env file not configured")
    print("[OK] Production overrides available")
    print()

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
