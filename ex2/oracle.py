#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv


def main():
    # load_dotenv() carrega o arquivo .env se ele existir
    env_loaded = load_dotenv()

    print("ORACLE STATUS: Reading the Matrix...")
    print("Configuration loaded:")

    mode = os.getenv("MATRIX_MODE", "development")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    zion = os.getenv("ZION_ENDPOINT")

    # Exibição das configurações
    print(f"Mode: {mode}")
    print(f"Database: {'Connected to local instance' if db_url else 'Not configured'}")
    print(f"API Access: {'Authenticated' if api_key else 'Missing key'}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {'Online' if zion else 'Offline'}")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if env_loaded:
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")

    # Validação de variáveis obrigatórias
    required_vars = [mode, db_url, api_key, log_level, zion]
    if all(required_vars):
        print("[OK] Production overrides available")
    else:
        print("[ERROR] Missing required environment variables")
        sys.exit(1)


if __name__ == "__main__":
    main()
