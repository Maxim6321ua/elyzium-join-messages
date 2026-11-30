# Повідомлення входу — Elyzium

[English](README.md) · **Українська**

Свої повідомлення про вхід і вихід: ранг, нік і випадкова фраза, кожному його мовою.

## Можливості
- Свої повідомлення про вхід і вихід: ранг, нік і випадкова фраза, кожному його мовою.

## Встановлення
1. Відкрийте **Releases** праворуч і завантажте **`endstone_join_messages-1.0.0-py3-none-any.whl`** з останнього релізу.
2. Скопіюйте файл `.whl` у папку `plugins/` вашого сервера [Endstone](https://github.com/EndstoneMC/endstone).
3. Перезапустіть сервер. У консолі має з’явитися `Enabling join_messages`.

**Вимоги:** Endstone 0.11 або новіший, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Інші плагіни Elyzium
- **elyzium-ranks** — необов’язково, дає додаткові можливості

## Команди
У плагіна немає команд.

## Дозволи
Власних дозволів немає.

Дозволи видаються будь-яким плагіном дозволів (на Elyzium — [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Налаштування
Стандартний конфіг — `src/endstone_join_messages/config.toml`; під час першого запуску він копіюється в `plugins/join_messages/config.toml` у папці сервера (правити там, потім перезапуск). Розділи/опції верхнього рівня: `join_format`, `leave_format`, `join_phrases`, `leave_phrases`.

## Мови
Усі тексти — ключі `ely.*`: гравець з українською мовою гри бачить українську, решта — англійську. Серверні тексти беруться з `lang.json`, вшитого у wheel. Форми й перекладні повідомлення чату перекладає клієнт, тож встановіть пак ресурсів **Elyzium Texts** з [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (без нього гравці бачитимуть сирі ключі на кшталт `ely.arena.title`).

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

---
Приватний репозиторій Timoxa Craft Studio (TCS). Частина набору плагінів Elyzium Network.
