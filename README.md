## CandyShop

### Pre-commit
В проекте используется инструмент [pre-commit](https://pre-commit.com), который запускает проверки кода перед созданием коммита.

Хуки настроены в режиме **check-only**: они не изменяют файлы автоматически, а только валят commit, если есть ошибки.
Если нужно привести код к стилю в корне проекта ввести в терминал команду: `black src`.

Команды:
```shell
# Установка
pre-commit install --install-hooks --hook-type pre-commit --hook-type commit-msg

# Удаление pre-commit хуков
pre-commit uninstall
pre-commit uninstall --hook-type commit-msg

# Просмотр хуков
cat .git/hooks/commit-msg

# Коммит без проверки
git commit -m "<message>" --no-verify

# Запуск хуков вручную
pre-commit run -a -v
  -a/--all-files прогнать хуки по всем файлам в репозитории
  -v/--verbose подробный вывод: какие хуки, какие файлы, диффы/сообщения, коды выводов
```
