# OCR_georgian

Проект по настройке OCR на базе **Tesseract** для печатного грузинского текста (`kat`): генерация синтетических изображений, запуск распознавания, выгрузка `.box`-разметки и сравнение предобработки.

## Структура
- `src/generate_dataset.py` — генерация тестовых изображений и эталонных `.txt` (на базе исходного `prog.py`, пути вынесены в аргументы).
- `src/run_ocr.py` — распознавание через `pytesseract` и выгрузка `.box` через CLI `tesseract`.
- `src/evaluate_ocr.py` — сравнение распознавания без предобработки и с бинаризацией Оцу (`OpenCV`), расчёт приближённой ошибки по эталону.
- `examples/` — тестовые изображения, `font_properties.txt` и пример разметки (`result.txt`).
- `docs/` — отчёт по проекту (`OCR_project_report_tex.pdf`, НИУ ВШЭ, МИЭМ).

## Стек
- Python 3.11, `Pillow`, `pytesseract`, `opencv-python`, `numpy`, Tesseract OCR (`kat.traineddata`, `NotoSansGeorgian-Regular.ttf`).

## Запуск
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python src/generate_dataset.py --font "C:\Tesseract-OCR\fonts\NotoSansGeorgian-Regular.ttf" --out-dir outputs
python src/run_ocr.py --image outputs\test_image.png --lang kat --box-out outputs\test_image
python src/evaluate_ocr.py --image outputs\test_image.png --gt outputs\test_image.txt --lang kat