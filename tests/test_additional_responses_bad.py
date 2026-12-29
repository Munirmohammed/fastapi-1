import pytest
from fastapi import FastAPI


def test_invalid_additional_response_key_raises_at_route_creation():
    # Keys are normalized and validated once, when the route is created
    # (normalize_additional_responses()), so an invalid key like "hello"
    # is rejected immediately with a clear error instead of waiting until
    # someone requests /openapi.json.
    app = FastAPI()
    with pytest.raises(ValueError, match="Invalid additional response status code"):

        @app.get(
            "/a",
            responses={"hello": {"description": "Not a valid additional response"}},
        )
        async def a():
            pass  # pragma: no cover
