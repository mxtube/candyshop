from http import HTTPStatus

import pytest
from httpx import AsyncClient

from api.schemas import User


class TestSignUpUser:

    post_path = '/api/v1/users/signup'

    @pytest.mark.parametrize(
        'request_body',
        [
            ({'email': ''}),
            ({'email': '', 'password': ''}),
            ({'email': 'ivan@example', 'password': 'qwerty'}),
            ({'email': 'ivan@1.1', 'password': 'qwerty'}),
            ({'email': '', 'password': '', 'firstname': ''}),
            ({'email': '', 'password': '', 'firstname': '', 'lastname': ''}),
            ({'email': '', 'password': '', 'firstname': '', 'lastname': '', 'middlename': ''}),
        ],
    )
    @pytest.mark.asyncio
    async def test_http_422(self, request_body, test_client: AsyncClient):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json=request_body)
        # THEN: response status code is 422
        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY

    @pytest.mark.asyncio
    async def test_http_409_duplicate_user(self, test_client: AsyncClient, users_cleaner: None):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json={'email': 'user@example.com', 'password': 'qwerty'})
        # THEN: response status code is 201
        assert response.status_code == HTTPStatus.CREATED
        # WHEN: send POST request with duplicate data
        response = await test_client.post(url=self.post_path, json={'email': 'user@example.com', 'password': 'qwerty'})
        # THEN: response status code is 409
        assert response.status_code == HTTPStatus.CONFLICT

    @pytest.mark.asyncio
    async def test_http_201(self, test_client: AsyncClient, users_cleaner: None):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json={'email': 'user@example.com', 'password': 'qwerty'})
        # THEN: response status code is 201
        assert response.status_code == HTTPStatus.CREATED
        # THEN: response body is valid
        response_body = response.json()
        assert set(response_body.keys()) == set(User.model_fields.keys())
