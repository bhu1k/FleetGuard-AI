
"""
Central configuration for FleetGuard AI.
"""

APP_NAME = "FleetGuard AI"
APP_ENV = "development"

# GPS monitoring configuration
ROUTE_DEVIATION_THRESHOLD_METERS = 100
ABNORMAL_STOP_THRESHOLD_MINUTES = 15

# Local AI configuration
LLM_MODEL = "qwen3.5:4b"
LLM_BASE_URL = "http://localhost:11434"
