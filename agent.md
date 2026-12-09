# CraftyRust — agent.md

Пам'ять проєкту і правила для агента. Читати першим разом із progress.md і plan.md.

## Команди (запускати з каталогу `server/`)
- Встановлення: JDK 25, Docker; `./gradlew build`
- Локальний сервер: `make dev` (Задача 1)
- Усі тести: `./gradlew test`
- Один тест: `./gradlew :core:test --tests "ua.craftyrust.core.SmokeTest"`
- CI: `.github/workflows/server.yml` запускає `./gradlew test` на кожен push і PR.
- Лінт/формат: `./gradlew spotlessCheck` / `spotlessApply`
- Бенчмарки: `./gradlew :building:jmh`

## Структура
Один приватний репозиторій `the6o6ep4/minecraft-rust-launcher`:
- `server/` — Gradle-проєкт плагінів: core, gather, crafting, building, privilege, raid, survival, loot, clans, sleepers, wipe; `config/` — YAML балансу.
- `native/` (Rust), `client/` (Fabric HUD), `modpack/` (packwiz), `art/` (арт-пайплайн), `launcher/` (форк Helios), `loadtest/`.
- Документи процесу в корені: spec.md, plan.md, progress.md, agent.md, CLAUDE.md.

## Обов'язкові правила процесу (spec-tdd)
1. Жодного робочого коду без погодженого spec.md і plan.md.
2. Перед кожною задачею: `git status --porcelain`; не порожньо → `git add -A && git commit -m "checkpoint: перед задачею N — <назва>"`; хеш `git rev-parse --short HEAD` у progress.md. Без `--allow-empty`. `git reset --hard` лише з дозволу Дими.
3. Строгий TDD: 🔴 тести першими (падають з правильної причини, показати вивід) → 🟢 мінімальний код → тести задачі, потім усі → ♻️ рефакторинг → оновити progress.md і agent.md → короткий звіт. Наступну задачу без запиту не починати.
4. Заборонено: видаляти, пропускати чи послаблювати тести; код до червоного тесту.
5. Зміна вимог: spec.md → plan.md → progress.md → тести → код; рішення сюди.
6. Неможливо автотестувати → ручна перевірка в progress.md.

## Домовленості з коду
- Пакет `ua.craftyrust.<модуль>`; Java 25; без I/O у головному потоці; лише планувальники, сумісні з Folia.
- Баланс тільки в YAML-конфігах, не в коді.
- Логіка (шкода, утримання, лут) — чисті класи без Bukkit, тестуються JUnit; адаптери Bukkit — тонкі.
- Гілки `step/<N>-<назва>`, PR з рев'ю, `main` завжди зелена.

## Рішення (дата · рішення · чому)
- 2026-12-08 · Paper-сервер + Fabric-клієнт · вся логіка на сервері, найбільша екосистема плагінів.
- 2026-12-08 · Minecraft 26.1.2 · найновіша версія, яку підтримує WeaponMechanics.
- 2026-12-08 · Лаунчер — форк Helios (MIT) · створений для одного сервера, вільна ліцензія.
- 2026-12-08 · Без Rust-сервера (Horizon/Pumpkin), залишаємось на Java · немає Paper-плагінів, незрілі; Дима погодився.
- 2026-12-08 · Rust лише як нативні бібліотеки через FFM · тільки для профільованих гарячих місць.
- 2026-12-09 · Claude робить рутину, Дима — акаунти, оплата, рішення, тест у грі · домовленість із Димою.
- 2026-12-09 · Процес за spec-tdd · запит Дими.
- 2026-12-09 · Тестовий сервер на ПК Дими (Docker), VPS лише для бети · відповідь Дими на Q1.
- 2026-12-09 · Арт генеруємо самі AI-агентами (Higgsfield + скрипти Blockbench), без художника; CC0 як запас · відповідь Дими на Q2.
- 2026-12-09 · Код приватний, один монорепозиторій the6o6ep4/minecraft-rust-launcher (server/, launcher/, modpack/) · відповідь Дими на Q3; простіше CI і спільні версії.

## Підводні камені
- WeaponMechanics відстає від нових версій Minecraft: перевіряти перед оновленням.
- Nexo платний, jar не класти в публічні репозиторії; EntityCulling і Sodium не перезаливати — тільки посилання на Modrinth.
- Жодних назв, моделей, звуків з Rust (Facepunch).
- MockBukkit може не підтримувати 26.x одразу — див. припущення A2 у spec.md.
