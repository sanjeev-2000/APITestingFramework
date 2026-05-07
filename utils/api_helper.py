from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

load_dotenv("configs/qa.env")


class APIHelper:

    def __init__(self):

        self.base_url = os.getenv("BASE_URL")

        self.timeout = 120000

        self.playwright = sync_playwright().start()

        self.request_context = (
            self.playwright.request.new_context(
                base_url=self.base_url,
                extra_http_headers={
                    "Content-Type": "application/json"
                }
            )
        )

    def get(self, endpoint, params=None):

        return self.request_context.get(
            endpoint,
            params=params,
            timeout=self.timeout
        )

    def post(self, endpoint, payload=None):

        return self.request_context.post(
            endpoint,
            data=payload,
            timeout=self.timeout
        )

    def put(self, endpoint, payload=None):

        return self.request_context.put(
            endpoint,
            data=payload,
            timeout=self.timeout
        )

    def patch(self, endpoint, payload=None):

        return self.request_context.patch(
            endpoint,
            data=payload,
            timeout=self.timeout
        )

    def delete(self, endpoint):

        return self.request_context.delete(
            endpoint,
            timeout=self.timeout
        )

    def close(self):

        self.request_context.dispose()
        self.playwright.stop()