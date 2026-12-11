# Credential Mapping Demo

This project is a small Flask web interface built on top of a verified discrete-math credential mapping core.

## Educational scope

This demo models credentials as a function

$$f : A \to P$$

where each account key $$ (\text{service}, \text{username}) \in A $$ maps to exactly one password value in $$P$$.

It is designed to demonstrate:

- direct function mapping
- image/range size $$|f(A)|$$
- injectivity checks
- reused-password collision sets
- preimages $$f^{-1}(\{p\})$$
- when a true inverse function $$f^{-1} : f(A) \to A$$ exists

It is **not** a real password manager and does **not** use secure storage.

## Files

- `credential_mapping_core_demo.py` - discrete math core logic
- `app.py` - Flask application
- `templates/index.html` - main interface
- `static/style.css` - styling
- `requirements.txt` - Python dependency list

## Run instructions

1. Open a terminal in the `credential_mapping/` folder.
2. Create and activate a virtual environment if desired.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the Flask app:

```bash
python app.py
```

5. Open the local URL shown in the terminal, typically:

```text
http://127.0.0.1:5000/
```

## Demo workflow

- Add or update credentials as ordered pairs mapped to password values.
- Use the lookup form to evaluate $$f(\text{service}, \text{username})$$.
- Watch the live stats update for $$|A|$$, $$|f(A)|$$, and injectivity.
- Use breach lookup to compute the preimage of a password and test whether a true inverse exists.
- Load the sample dataset or reset to the empty mapping for presentation.
