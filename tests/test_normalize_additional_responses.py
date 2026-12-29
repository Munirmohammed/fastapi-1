import pytest
from fastapi import FastAPI
from fastapi.utils import normalize_additional_responses


def test_normalizes_case_insensitive_keys():
    normalized = normalize_additional_responses(
        {
            "5xx": {"description": "server error"},
            "DEFAULT": {"description": "default"},
            200: {"description": "ok"},
            "404": {"description": "not found"},
        }
    )
    assert normalized == {
        "5XX": {"description": "server error"},
        "default": {"description": "default"},
        200: {"description": "ok"},
        "404": {"description": "not found"},
    }


def test_rejects_colliding_keys_after_normalization():
    with pytest.raises(ValueError, match="Duplicate status code"):
        normalize_additional_responses(
            {
                "5xx": {"description": "lower"},
                "5XX": {"description": "upper"},
            }
        )


def test_rejects_invalid_range_key():
    with pytest.raises(ValueError, match="Invalid additional response status code"):
        normalize_additional_responses({"6XX": {"description": "not a thing"}})


def test_rejects_malformed_range_key():
    with pytest.raises(ValueError, match="Invalid additional response status code"):
        normalize_additional_responses({"5x": {"description": "not a thing"}})


def test_route_creation_rejects_colliding_responses_keys():
    app = FastAPI()
    with pytest.raises(ValueError, match="Duplicate status code"):

        @app.get(
            "/",
            responses={
                "5xx": {"description": "lower"},
                "5XX": {"description": "upper"},
            },
        )
        async def read_root():
            return {}  # pragma: no cover


def test_route_creation_rejects_invalid_responses_key():
    app = FastAPI()
    with pytest.raises(ValueError, match="Invalid additional response status code"):

        @app.get("/", responses={"6XX": {"description": "not a thing"}})
        async def read_root():
            return {}  # pragma: no cover
