#!/usr/bin/env just --justfile
set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

compose := "docker compose -f docker-compose.yaml"
compose_test := "docker compose -f docker-compose.yaml -f docker-compose-test.yaml"

default:
    just --list

db service="db":
    just clean
    {{ compose }} up {{ service }}

compose:
    @echo 'Compose Runner'
    just clean
    {{ compose }} up --build

clean:
    {{ compose }} down -v --remove-orphans

test *args:
    {{compose_test}} run --rm tests pytest -vv -s /code/app/tests {{args}}

schema:
    @echo 'Generate pydantic schemas from openapi'
    datamodel-codegen
