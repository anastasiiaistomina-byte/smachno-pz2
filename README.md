# Смачно! — ПЗ №2

Індивідуальний навчальний проєкт. Каркаси трьох мікросервісів, три незалежні PostgreSQL, фронтенд Nginx, RabbitMQ та Prometheus. На ПЗ №2 бізнес-функції ще не реалізуються.

## Запуск у Windows
1. Встановіть Docker Desktop (Linux containers, WSL 2) за офіційною інструкцією: https://docs.docker.com/desktop/setup/install/windows-install/
2. Запустіть Docker Desktop. Розпакуйте ZIP, увійдіть у папку smachno-pz2, де лежить docker-compose.yml. Відкрийте PowerShell у цій папці.
3. Виконайте по черзі:

```powershell
Copy-Item .env.example .env
docker compose config --quiet
docker compose up -d --build
docker compose ps
docker compose logs --tail=20
```

Перше завантаження образів може зайняти кілька хвилин. Усі паролі в .env.example — лише демонстраційні; не використовуйте їх у реальному застосунку. Не публікуйте .env у GitHub.

## Перевірка та скріншоти
- Рисунок 1: схема architecture.png (вже є).
- Рисунок 2: результат команди docker compose ps. Має бути 9 контейнерів.
- Рисунок 3: http://localhost:8080 — три сервіси працюють, підключення до БД перевірено.
- Рисунок 4: http://localhost:15672 — RabbitMQ, логін food, пароль food_demo_pwd.
- Рисунок 5: http://localhost:9090/targets — Prometheus, 3 цілі сервісів і сам Prometheus у стані UP.
- Рисунок 6: http://localhost:8080/api/users/health — фактична JSON-відповідь сервісу.
  Також можна відкрити /api/menu/health та /api/orders/health.
- У Prometheus запит `food_database_up` очікувано має значення 1 для трьох сервісів.

RabbitMQ на цьому етапі лише запускається. Обмін прикладними подіями буде реалізовано у ПЗ №4.

## Зупинка
```powershell
docker compose down
```

Дані в іменованих томах зберігаються. Якщо виникла помилка, надішліть результат docker compose ps і docker compose logs --tail=50.
Вставте справжні знімки у звіт, доповніть результати та збережіть у PDF. Код і конфігурацію викладіть у власний репозиторій GitHub без .env.
