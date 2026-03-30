from http import HTTPStatus

import pytest
from httpx import AsyncClient

from api.schemas import TokenResponse, User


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
    async def test_http_400(self, request_body, test_client: AsyncClient):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json=request_body)
        # THEN: response status code is 400
        assert response.status_code == HTTPStatus.BAD_REQUEST
        response_body = response.json()
        assert response_body == {
            'http_code': 400,
            'http_message': 'Bad Request',
            'more_information': 'Неправильный формат запроса',
        }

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


class TestSignInUser:

    post_path = '/api/v1/users/signin'
    sign_up_post_path = '/api/v1/users/signup'

    @pytest.mark.asyncio
    async def test_http_200(self, test_client: AsyncClient, users_cleaner: None):
        # GIVEN: created user
        request_body = {'email': 'user@example.com', 'password': 'qwerty'}
        response = await test_client.post(url=self.sign_up_post_path, json=request_body)
        assert response.status_code == HTTPStatus.CREATED
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json=request_body)
        # THEN: response status code is 400
        assert response.status_code == HTTPStatus.OK
        response_body = response.json()
        assert set(response_body.keys()) == set(TokenResponse.model_fields.keys())

    @pytest.mark.parametrize(
        'request_body',
        [
            ({'email': ''}),
            ({'email': '', 'password': ''}),
            ({'email': 'ivan@example', 'password': 'qwerty'}),
            ({'email': 'ivan@1.1', 'password': 'qwerty'}),
            ({'email': '', 'password': '', 'firstname': ''}),
        ],
    )
    @pytest.mark.asyncio
    async def test_http_400(self, test_client: AsyncClient, request_body):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json=request_body)
        # THEN: response status code is 400
        assert response.status_code == HTTPStatus.BAD_REQUEST
        response_body = response.json()
        assert response_body == {
            'http_code': 400,
            'http_message': 'Bad Request',
            'more_information': 'Неправильный формат запроса',
        }

    @pytest.mark.asyncio
    async def test_http_401_wrong_user(self, test_client: AsyncClient):
        # GIVEN: running server
        # WHEN: send POST request
        response = await test_client.post(url=self.post_path, json={'email': 'user@example.com', 'password': 'qwerty'})
        # THEN: response status code is 401
        assert response.status_code == HTTPStatus.UNAUTHORIZED
        response_body = response.json()
        assert response_body == {
            'http_code': 401,
            'http_message': 'Unauthorized',
            'more_information': 'Неверный логин или пароль',
        }
