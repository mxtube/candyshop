#!/usr/bin/env just --justfile
set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

compose := "docker compose -f docker-compose.yaml"
compose_test := "docker compose -f docker-compose.yaml -f docker-compose-test.yaml"

default:
    just --list

services *args:
    just clean
    {{ compose }} up {{ args }}

compose:
    @echo 'Compose Runner'
    just clean
    {{ compose }} up --build

clean:
    {{ compose }} down -v --remove-orphans

tests *args:
    {{compose_test}} run --rm tests pytest /code/app/tests {{args}}

schemas:
    @echo 'Generate pydantic schemas from openapi'
    datamodel-codegen
