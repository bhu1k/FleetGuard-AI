
from fleetguard.config import APP_NAME, APP_ENV, LLM_MODEL


def main():
    print("================================")
    print(f"       {APP_NAME.upper()}")
    print("================================")
    print(f"Application environment: {APP_ENV}")
    print(f"AI model: {LLM_MODEL}")
    print("Fleet intelligence system starting...")
    print("Application status: INITIALISING")
    print("================================")


if __name__ == "__main__":
    main()
