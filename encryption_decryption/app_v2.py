from flask import Flask, render_template, request

from affine_stage1_stage2_v2 import (
    affine_decrypt_password,
    affine_decrypt_password_with_a,
    affine_encrypt_password,
    affine_encrypt_password_with_a,
    analyze_demo_functions,
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    result_label = None
    error = None
    sample_password = ""
    selected_function = "bijective"

    comparison = analyze_demo_functions()

    if request.method == "POST":
        sample_password = request.form.get("sample_password", "").strip()
        selected_function = request.form.get("selected_function", "bijective")
        action = request.form.get("action")

        if selected_function not in comparison:
            selected_function = "bijective"

        analysis = comparison[selected_function]
        a_value = analysis.a_value

        try:
            if action == "encrypt":
                if selected_function == "bijective":
                    result = affine_encrypt_password(sample_password)
                else:
                    result = affine_encrypt_password_with_a(sample_password, a_value)
                result_label = f"Encrypted output using a = {a_value}"
            elif action == "decrypt":
                if selected_function == "bijective":
                    result = affine_decrypt_password(sample_password)
                    result_label = f"Decrypted output using a = {a_value}"
                else:
                    result = affine_decrypt_password_with_a(sample_password, a_value)
                    result_label = f"Decrypted output using a = {a_value}"
            else:
                error = "Choose Encrypt or Decrypt."
        except ValueError as exc:
            error = str(exc)

        comparison = analyze_demo_functions()

    return render_template(
        "index_v2.html",
        sample_password=sample_password,
        selected_function=selected_function,
        result=result,
        result_label=result_label,
        error=error,
        comparison=comparison,
    )


if __name__ == "__main__":
    app.run(debug=True)
