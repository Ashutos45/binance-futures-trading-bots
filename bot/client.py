import os
from typing import Optional

from dotenv import load_dotenv
from binance.client import Client
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from .logging_config import get_logger


load_dotenv()
logger = get_logger()


class BinanceConfig:
    API_KEY: Optional[str] = os.getenv("BINANCE_API_KEY")
    API_SECRET: Optional[str] = os.getenv("BINANCE_API_SECRET")


class BinanceFuturesClient:

    def __init__(self) -> None:
        if not BinanceConfig.API_KEY or not BinanceConfig.API_SECRET:
            raise EnvironmentError(
                "BINANCE_API_KEY and BINANCE_API_SECRET must be defined in environment variables"
            )

        self._client: Optional[Client] = None

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(Exception),
        reraise=True,
    )
    def _initialize_client(self) -> Client:

        logger.info("Initializing Binance Futures Testnet client")

        client = Client(
            api_key=BinanceConfig.API_KEY,
            api_secret=BinanceConfig.API_SECRET,
            testnet=True,
        )

        server_time = client.futures_time()

        logger.info(f"Connected to Binance Futures Testnet | server_time={server_time}")

        return client

    def get(self) -> Client:

        if self._client is None:
            self._client = self._initialize_client()

        return self._client

    def health_check(self) -> bool:

        try:
            client = self.get()
            client.futures_ping()
            logger.info("Binance Futures Testnet health check successful")
            return True

        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return False


_client_instance: Optional[BinanceFuturesClient] = None


def get_client() -> Client:
    global _client_instance

    if _client_instance is None:
        _client_instance = BinanceFuturesClient()

    return _client_instance.get()