# Affine Cipher Stage 7 Flask Demo

This folder contains the Stage 7 website interface for the Chapter 7 affine cipher educational demo.

## Folder structure

```text
stage7_affine_demo/
├── app_v2.py
├── affine_stage1_stage2_v2.py
├── test_app_v2.py
├── requirements.txt
├── static/
│   └── style_v2.css
└── templates/
    └── index_v2.html
```

## What each file does

- `affine_stage1_stage2_v2.py`: mathematical logic and automated tests from Stages 1-7
- `app_v2.py`: Flask website entry point for the Stage 7 comparison interface
- `test_app_v2.py`: Flask route tests for the website interface
- `templates/index_v2.html`: HTML interface
- `static/style_v2.css`: styling
- `requirements.txt`: Flask dependency

## What Stage 7 adds

Stage 7 compares two affine functions on the alphabet A-Z:

- Bijective demo: `f(x) = (5x + 8) mod 26`
- Non-bijective comparison: `g(x) = (2x + 8) mod 26`

The website shows:

- encryption and decryption for the bijective function
- encryption for the non-bijective comparison function
- duplicate outputs
- missing codomain elements
- whether each function is one-to-one, onto, bijective, and invertible
- an explanation of why the non-bijective example has no inverse function on A-Z

## Install Flask

```bash
pip install -r requirements.txt
```

## Run mathematical tests

```bash
python affine_stage1_stage2_v2.py test
```

## Run Flask route tests

```bash
python -m unittest test_app_v2.py
```

## Run the website

```bash
python app_v2.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Educational note

This affine cipher is a classroom demonstration of one-to-one, onto, bijective, and inverse functions. It should not be used as real password security.
