ROB VISUALS — сборка Windows EXE

ВАЖНО: внутри архива пока нет готового EXE. Здесь исходник лаунчера и сборка,
которая создаёт настоящий ROB-VISUALS.exe на Windows.

Вариант 1 — на Windows:
1. Установи Python 3.11 или новее с python.org (отметь Add Python to PATH).
2. Запусти BUILD_EXE.bat двойным щелчком.
3. Готовый файл появится в dist\ROB-VISUALS.exe.

Вариант 2 — облачная сборка GitHub:
1. Создай репозиторий GitHub и загрузи туда все файлы этой папки.
2. Открой вкладку Actions.
3. Выбери Build ROB VISUALS EXE → Run workflow.
4. После завершения открой запуск и скачай artifact ROB-VISUALS-Windows.
5. Распакуй artifact — внутри будет ROB-VISUALS.exe.

Лаунчер открывает Steam по App ID 4262460 и сайт проекта. Проверь App ID игры.
Графика, растяжение, прицел и скины пока не применяются внутри игры.
Лаунчер не меняет DLL, память игры и античит.
