import uvicorn
from cryptopilot.config import settings
from cryptopilot.logging_config import configure_logging

def main() -> None:
    configure_logging()
    uvicorn.run("cryptopilot.api:app", host=settings.host, port=settings.port, reload=False)

if __name__ == "__main__":
    main()
