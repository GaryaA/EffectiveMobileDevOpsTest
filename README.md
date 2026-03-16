# EffectiveMobileDevOpsTest
Простое веб-приложение, доступное пользователю через nginx, запущенные в Docker-контейнерах.

Приложение содержит два docker контейнера nginx и backend. Nginx является прокси до backend.

Запустить 
- docker compose up --build 

Проверить 
- curl http://localhost/

Nginx редиректит запросы к backend через директиву proxy_pass.

Были использованы такие технологии, как docker, docker compose, nginx, python.
