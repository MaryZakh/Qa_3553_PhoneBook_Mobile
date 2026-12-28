# PhoneBook_Mobile: стартовый комплект студента

1. Откройте `docs/STUDENT_SETUP_WINDOWS.md` или `docs/STUDENT_SETUP_MACOS.md` и пройдите подготовку до первого занятия.
2. Положите папку проекта в путь **только из латинских букв** (`C:\QA\PhoneBook_Mobile` или `~/QA/PhoneBook_Mobile`).
3. Скопируйте `.env.example` в `.env` и впишите свои `PB_EMAIL` и `PB_PASSWORD`. `.env` в Git не попадает.
4. Проверка окружения: `python tools/check_environment.py` (из виртуального окружения проекта).

В комплекте нет тестов и классов экранов: их вы напишете на занятиях. Capabilities для Appium Inspector: `docs/CAPABILITIES.md`.
Папки `tests/` и `screens/` создаются по ходу занятий (`tests/` уже есть, пустая).
