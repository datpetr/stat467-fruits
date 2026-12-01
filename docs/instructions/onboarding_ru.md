# STAT 467: инструкция для группы 31

Проект: многомерный анализ данных SkillCraft1 (UCI, id 272). Группа 31: Петр (руководитель проекта), Лиза, Сэм.
Репозиторий: https://github.com/datpetr/stat467-skillcraft (приватный).
Анализ заканчиваем и замораживаем **17 декабря**. 17-24 декабря идет подготовка презентации. Загрузка на ODTUClass: **25 декабря**.

## Порядок действий (чек-лист)
1. Принять два письма в Gmail: приглашение GitHub и доступ к календарю.
2. Включить календарь STAT 467 – Group 31 и увидеть дедлайны.
3. Настроить GitHub: аккаунт, git, вход.
4. Установить VS Code, git, uv.
5. Скачать проект и выполнить `uv sync`.
6. Прочитать README, SKILL.md и файл своего модуля.
7. Открыть ноутбук в VS Code и выбрать ядро.
8. Работать только в ветке `master`.

## 1. Gmail: что принять
- **Приглашение GitHub.** Письмо "invited you to collaborate on stat467-skillcraft". Нажми **View invitation**, затем **Accept**. Пока приглашение не принято, репозиторий показывает "404".
- **Доступ к календарю.** Письмо о том, что календарь **STAT 467 – Group 31** открыт для тебя. Добавь календарь. Если письма нет, скажи Петру: он проверит настройки доступа.

## 2. Google Calendar: как увидеть дедлайны
- Слева, в блоке **Other calendars**, поставь галочку у **STAT 467 – Group 31**.
- Задачи и дедлайны стоят в верхней строке "all-day". Если видно только "2 more", нажми на него или на стрелку под "GMT+3": строка раскроется.
- Режим **Schedule** показывает все события списком.
- Свои задачи ищи по префиксу: `[Petr]`, `[Liza]`, `[Sam]`, `[All]`.
- Встречи проходят в 20:00 по Стамбулу.
- Чтобы получать напоминания на почту: настройки календаря, затем Event notifications.

## 3. GitHub: настройка
1. **Аккаунт.** Зарегистрируйся на https://github.com/signup и отправь Петру свой username.
2. **Git.** Установи с https://git-scm.com/downloads, проверка: `git --version`. Укажи имя и почту, как в GitHub:
   ```
   git config --global user.name "Имя Фамилия"
   git config --global user.email "почта@gmail.com"
   ```
3. **Вход.** Проще всего через GitHub CLI. macOS: `brew install gh`. Windows: `winget install --id GitHub.cli`. Затем `gh auth login`: GitHub.com, HTTPS, вход через браузер. Без CLI VS Code предложит войти при первом `git clone`.
4. **Проверка.** После первого push коммит виден на https://github.com/datpetr/stat467-skillcraft/commits/master.

Для Петра: в Settings, Collaborators, у Лизы и Сэма право записи. В Settings, Branches, ветка по умолчанию `master`. Репозиторий остается приватным.

## 4. Установка программ
- **VS Code:** https://code.visualstudio.com/. Расширения: **Jupyter** и **Python**.
- **uv** (официальная страница: https://docs.astral.sh/uv/getting-started/installation/)
  - macOS, Terminal:
    ```
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
  - Windows, PowerShell:
    ```
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
  - После установки открой новое окно терминала. Проверка: `uv --version`.

## 5. Скачать проект
```
mkdir -p ~/Documents/private/projects && cd ~/Documents/private/projects
git clone https://github.com/datpetr/stat467-skillcraft.git
cd stat467-skillcraft
uv sync
```
`uv sync` создает `.venv` и ставит точные версии пакетов из `uv.lock`. Ветки не создаем, работаем только в `master`. Проверка: `uv run pytest` (должны пройти 2 теста).

## 6. Что читать (по порядку)
1. `README.md`: структура проекта и таблица модулей.
2. `SKILL.md`: строгие правила кода, текста и git.
3. `CONTRIBUTING.md`: краткая версия правил.
4. `docs/instructions/`: `uv_setup.md`, `github_setup.md`, `git_workflow.md`, `team_tools.md`.
5. Твой модуль: `docs/modules/module_XX.md`. В нем задачи, дедлайн и контрольные значения.

## 7. Jupyter в VS Code (Python)
Документация: https://code.visualstudio.com/docs/datascience/jupyter-notebooks
1. Открой папку проекта в VS Code (File, Open Folder).
2. Открой ноутбук своего модуля `notebooks/module_XX_<name>.ipynb`.
3. Нажми **Select Kernel** в правом верхнем углу (или команда **Notebook: Select Notebook Kernel**).
4. Выбери интерпретатор из `.venv`: `.venv/bin/python` на macOS, `.venv\Scripts\python.exe` на Windows. Либо ядро `project-kernel`.
5. Запуск ячейки: Shift+Enter.
6. Если ядра нет в списке: выполни `uv sync` и перезагрузи окно VS Code.

Jupyter в браузере: один раз `uv run ipython kernel install --user --name=project-kernel`, затем `uv run jupyter lab`.

## 8. R в Jupyter (по желанию)
Проект написан на Python. Один ноутбук работает на одном ядре, поэтому R используй в отдельном `.ipynb`.
Документация: https://irkernel.github.io/installation
1. Установи R с https://www.r-project.org.
2. Ядру нужна команда `jupyter` в PATH. Запускай R из папки проекта: `uv run R`.
3. В консоли R:
   ```
   install.packages('IRkernel')
   IRkernel::installspec()
   ```
4. Перезапусти VS Code. В ноутбуке: Select Kernel, Select Another Kernel..., Jupyter Kernel, R.

## 9. Где что писать
| Что | Куда |
|---|---|
| Очистка данных, преобразования | `src/skillcraft/preprocessing.py` |
| Тесты и модели | `src/skillcraft/analysis.py` |
| Графики | `src/skillcraft/plotting.py` |
| Пути и константы | `src/skillcraft/config.py` (только по согласованию с Петром) |
| Анализ, графики, таблицы, текст | свой ноутбук `notebooks/module_XX_<name>.ipynb` |
| Итоговый отчет | `notebooks/main_analysis.ipynb` (заполняет Петр при заморозке) |
| Выводы по модулю | `docs/conclusions/module_XX_conclusion.md` (шаблон `_template.md`) |
| Картинки | `figures/` через `plotting.save_figure` |

В своем ноутбуке можно писать короткий код (до 15 строк в ячейке). Длинное и переиспользуемое выносим в `src/` и импортируем. После каждой картинки и таблицы три части: **Observation** (что видно), **Statistical evidence** (числа, p-value, размер эффекта), **Conclusion** (что это значит). Пакеты ставим только через `uv add`, никогда через `pip install`.

## 10. Рабочий цикл git (только master)
```
git pull --rebase origin master
# работа над своим модулем
uv run ruff format .
uv run ruff check .
uv run pytest
git add <свои файлы>
git commit -m "module 03: add box_m"
git pull --rebase origin master
git push origin master
```
- Правь только файлы своего модуля. Общие файлы (`config.py`, `pyproject.toml`, `uv.lock`, `main_analysis.ipynb`) меняй по одному: предупреди группу и сделай push сразу.
- Никогда не делай `git push --force`.
- Push отклонен (non-fast-forward): `git pull --rebase origin master`, затем push снова.

## 11. Работа с ИИ-ассистентом
1. В начале каждого чата дай ассистенту полный текст `SKILL.md` и напиши: "Следуй этому файлу строго".
2. Дай ему файл своего модуля `docs/modules/module_XX.md`.
3. Назови файл и функцию, которые он может менять. Он трогает только твой модуль.
4. Правила для ассистента: только `uv add` и `uv run`; без воды, эмодзи и громких слов, только факты и числа; простой код, который ты сам можешь объяснить; вся логика в `src/`; Observation, Statistical evidence, Conclusion после каждого рисунка и таблицы.
5. Ты отвечаешь за каждую строку. На защите спросят, почему выбран метод. Turnitin проверяет работы: не копируй анализ из литературы или чужих работ.

## 12. Модули, исполнители, сроки
| Модуль | Метод | Исполнитель | Срок |
|---|---|---|---|
| 01 | Очистка данных | Петр | 3 дек |
| 02 | EDA | Сэм | 6 дек |
| 04a | PCA, PCR | Лиза | 8 дек |
| 03a | Допущения: Mardia, выбросы, Box's M | Сэм | 10 дек |
| 03b | Hotelling T2, MANOVA | Петр | 10 дек |
| 04b | Факторный анализ | Сэм | 11 дек |
| 05a | LDA | Лиза | 13 дек |
| 05b | QDA, точность "в пределах 1" | Сэм | 13 дек |
| 06 | Кластеризация | Петр | 13 дек |
| 07 | CCA (бонус) | Сэм | 15 дек |
| 09 | Презентация | Лиза, все | 17-24 дек |

Если срок сорван, модуль забирает другой: 02 и 03a Петр (с 7 и 11 дек), 04b Лиза (с 12 дек), 05b Лиза (с 14 дек). Модуль 07 тогда отпадает.

Проверка Петром: 14-16 декабря. Заморозка результатов: 17 декабря. Репетиции: 21, 22, 23 декабря в 20:00. Загрузка: 25 декабря.

## Если что-то не работает
- "Repository not found": приглашение не принято или `gh auth login` выполнен под другим аккаунтом.
- Ядра нет в VS Code: `uv sync`, затем перезагрузка окна.
- Конфликт файлов: разбор в `docs/instructions/git_workflow.md`.
