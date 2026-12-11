# LOCALIZE MATE — Translation & Localization QA

LocalizeMate helps product and content teams prepare multilingual copy without breaking code placeholders, links, product names, or variables.

## Features
- Detect missing or altered `{variables}`, `%s`, and `{0}` placeholders.
- Compare protected URLs and HTML tags.
- Flag unusually long translations for UI review.
- Generate translations while preserving placeholders and product names.

## Run
```bash
python -m unittest discover -s tests -v
python main.py check samples/strings.json
python main.py translate samples/strings.json --target "Nigerian Pidgin" --ai
```
Set `AI_API_KEY` for optional translation drafting. Translation quality and cultural nuance require a fluent human reviewer. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
