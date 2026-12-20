# Заняття 3: Стартовий набір «Робота з AI API: від чату до коду»

Цей набір дозволяє запустити перший виклик **Google Gemini API** (безкоштовно, без банківської картки) і автоматизувати 5 тестів із ДЗ-2 **без знання `git` і GitHub**.

Оберіть один із двох шляхів нижче:
- **Шлях A (Google Colab)** — якщо ви працюєте лише в браузері, на робочому ПК без прав адміністратора або хочете стартувати за 2 хвилини без локального встановлення.
- **Шлях B (Локально на Windows / macOS / Linux)** — якщо хочете налаштувати повноцінне середовище розробки за допомогою **Python 3.11+** та локального AI-помічника (**Antigravity**, **Codex App**, **Claude Code Desktop**, **VS Code + розширення** або **CLI-агент**).

---

## Крок 0 (для обох шляхів): отримайте безкоштовний API-ключ

1. Перейдіть на [aistudio.google.com/apikey](https://aistudio.google.com/apikey) під **особистим** Google-акаунтом (не робочим).
2. Натисніть **Create API key** і скопіюйте ключ (виглядає як `AIza...`).
3. **Головне правило безпеки:** ніколи не вставляйте ключ у Python-код, у скриншоти, у звіт для LMS і **не вставляйте ключ у чат AI-агенту**.

---

## Шлях A: Google Colab (найшвидше, без локального встановлення і без `git`)

1. Відкрийте файл `Lesson3_AI_API_Starter.ipynb` у [Google Colab](https://colab.research.google.com/) (завантажте його з LMS або відкрийте посилання, яке надасть викладач).
2. Натисніть **Файл -> Зберегти копію на Диску** (*File -> Save a copy in Drive*).
3. У лівій панелі Colab натисніть іконку **ключика (Secrets)**.
4. Додайте секрет:
   - Name: `GEMINI_API_KEY`
   - Value: ваш ключ `AIza...`
   - Увімкніть перемикач **Notebook access** (синій / зелений).
5. Запускайте клітинки зверху вниз (**Shift + Enter** або кнопка **Play**).

> Секрети Colab **не зберігаються** у файлі ноутбука — коли ви ділитеся посиланням на Colab для ДЗ, викладач не бачить ваш ключ.

---

## Шлях B: Локально (Windows / macOS / Linux, без `git`)

### 1. Встановіть Python 3.11+ (обов'язково перед запуском коду)

- **Windows:**
  1. Завантажте інсталятор Python 3.11+ (наприклад, 3.12) з [python.org/downloads](https://www.python.org/downloads/).
  2. На **першому екрані інсталятора обов'язково поставте галочку `Add python.exe to PATH`** внизу вікна!
  3. Натисніть **Install Now**.
  4. Після встановлення закрийте й відкрийте новий термінал (або перезапустіть Antigravity / VS Code).
- **macOS:** встановіть пакет `.pkg` з [python.org/downloads](https://www.python.org/downloads/) або виконайте `brew install python@3.12`.
- **Перевірка у терміналі:**
  - Windows (PowerShell): `python --version` (або `py --version`)
  - macOS / Linux: `python3 --version`

### 2. Розпакуйте стартовий архів

Завантажте `lesson3-starter.zip` із LMS і розпакуйте в просту папку **без кирилиці та пробілів у шляху** (наприклад, `C:\ai-course\lesson3` на Windows або `~/ai-course/lesson3` на macOS).

### 3. Встановіть AI-помічника для коду (один на вибір)

Оберіть зручний формат — агент допоможе створити віртуальне середовище `.venv`, встановити пакети та розшифрувати будь-яку помилку:

- **Рівень 1 (окремий десктопний додаток, найпростіше):** **Antigravity**, **Codex App** або **Claude Code Desktop** — відкрийте розпаковану папку `lesson3` прямо в додатку.
- **Рівень 2 (редактор + розширення):** [VS Code](https://code.visualstudio.com/) + розширення **GitHub Copilot**, **Codex**, **Claude Code** або **Cline** (відкрийте папку через *File -> Open Folder*).
- **Рівень 3 (для досвідчених, термінал):** CLI-агенти (`claude`, `codex`, `gemini`) у папці проєкту.

### 4. Налаштуйте середовище за допомогою AI-агента (1 промпт)

Відкрийте чат вашого AI-помічника в папці `lesson3` і надішліть цей промпт:

```text
Перевір версію Python 3.11+ у цій папці, створи віртуальне середовище .venv,
встанови залежності з requirements.txt і скопіюй .env.example у .env.
Показуй кожну команду перед запуском і не відкривай файл .env після того,
як я додам туди ключ.
```

**3 правила безпеки роботи з локальним агентом:**
1. **Читаємо перед Approve:** дивіться, яку саме команду агент просить виконати (уникайте видалення файлів поза папкою курсу).
2. **Ключ у `.env` — тільки руками:** відкрийте `.env` у редакторі й вставте `GEMINI_API_KEY=...` самостійно; не пишіть ключ у чат агенту.
3. **Помилка = контекст для агента:** якщо щось впало, скопіюйте текст помилки (без ключа!) у чат агенту — він підкаже точне виправлення.

<details>
<summary>Якщо хочете налаштувати все вручну без AI-агента (команди терміналу)</summary>

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Далі відкрийте файл `.env` у редакторі та замініть `вставте_свій_ключ_сюди` на ваш справжній ключ із Google AI Studio.

</details>

---

## Що лежить у папці `starter/` і як запускати

| Файл | Призначення | Команда запуску (Windows) | Команда запуску (macOS / Linux) |
|---|---|---|---|
| `01_hello_api.py` | **Практика 1:** перший виклик Gemini API + підрахунок токенів | `.venv\Scripts\python.exe 01_hello_api.py` | `.venv/bin/python 01_hello_api.py` |
| `02_batch_eval.py` | **Практика 2 і ДЗ-3 (віха П2):** Structured Outputs (Pydantic) + автопрогін 5 тестів + оцінка вартості | `.venv\Scripts\python.exe 02_batch_eval.py` | `.venv/bin/python 02_batch_eval.py` |
| `llm.py` | **Бонус / демо:** єдина обгортка `llm()` для Google / OpenAI / Anthropic із retry при `429` | `.venv\Scripts\python.exe llm.py` | `.venv/bin/python llm.py` |
| `Lesson3_AI_API_Starter.ipynb` | Готовий ноутбук для **Google Colab** (усе те саме в браузері) | Відкрити у Google Colab | Відкрити у Google Colab |
| `.env.example` | Шаблон змінних середовища (модель за замовчуванням: `gemini-4-hydrogen`) | Скопіювати в `.env` | Скопіювати в `.env` |
| `.gitignore` | Захист від випадкового потрапляння `.env` і `.venv` у Git (якщо користуєтесь Git) | Автоматично | Автоматично |

---

## Часті помилки та швидке рішення

- **`python не розпізнано` (Windows):** перевстановіть Python 3.11+ із галочкою `Add python.exe to PATH`, або використовуйте `py` замість `python`, і перезапустіть термінал / VS Code.
- **`Не знайдено GEMINI_API_KEY` / `KeyError`:**
  - локально: перевірте, що файл називається саме `.env` (а не `.env.txt` і не `.env.example`) і лежить поруч зі скриптами;
  - у Colab: увімкніть перемикач **Notebook access** навпроти `GEMINI_API_KEY` у панелі Secrets.
- **`401 Unauthorized` / `API_KEY_INVALID`:** зайвий пробіл на початку/в кінці ключа або ключ відкликаний — перегенеруйте ключ на `aistudio.google.com/apikey`.
- **`404 Not Found` (модель не знайдена):** змініть `GEMINI_MODEL=gemini-2.5-flash` у файлі `.env` (або в змінній `MODEL` у Colab).
- **`429 RESOURCE_EXHAUSTED`:** ви досягли безкоштовного ліміту запитів на хвилину (RPM). Зачекайте 30–60 секунд або збільште `time.sleep(2.0)` у циклі `02_batch_eval.py`.
- **Помилка PowerShell `running scripts is disabled`:** запускайте Python напряму через `.venv\Scripts\python.exe 01_hello_api.py` — тоді навіть не потрібно активувати `.venv` через `Activate.ps1`.
