from __future__ import annotations

from typing import Any, Dict, List, Tuple

from flask import Flask, render_template, request

from credential_mapping_core_demo import CredentialMappingDemo

app = Flask(__name__)
credential_demo = CredentialMappingDemo()


SampleRow = Tuple[str, str, str]


def build_sample_demo() -> CredentialMappingDemo:
    demo = CredentialMappingDemo()
    sample_rows: List[SampleRow] = [
        ("Gmail", "alice", "p1"),
        ("GitHub", "alice", "p2"),
        ("Canvas", "alice", "p1"),
        ("Bank", "alice", "p3"),
        ("Discord", "andrew", "p4"),
    ]
    for service, username, password in sample_rows:
        demo.add_or_update_credential(service, username, password)
    return demo


def build_view_model() -> Dict[str, Any]:
    reused_passwords = {
        password: sorted(accounts)
        for password, accounts in credential_demo.list_reused_passwords().items()
    }
    credentials = sorted(
        (service, username, password)
        for (service, username), password in credential_demo.credentials.items()
    )
    stats = {
        "domain_size": len(credential_demo.credentials),
        "image_size": len(credential_demo.image()),
        "injective": credential_demo.is_injective(),
    }
    return {
        "credentials": credentials,
        "reused_passwords": reused_passwords,
        "stats": stats,
    }


@app.route("/", methods=["GET", "POST"])
def index() -> str:
    global credential_demo

    context: Dict[str, Any] = {
        "message": None,
        "error": None,
        "lookup_result": None,
        "breach_result": None,
    }

    if request.method == "POST":
        action = request.form.get("action", "")

        try:
            if action == "add_update":
                service = request.form.get("service", "").strip()
                username = request.form.get("username", "").strip()
                password = request.form.get("password", "").strip()

                if not service or not username or not password:
                    raise ValueError("Service, username, and password are all required.")

                credential_demo.add_or_update_credential(service, username, password)
                context["message"] = f"Saved f(({service}, {username})) = {password}."

            elif action == "lookup":
                service = request.form.get("lookup_service", "").strip()
                username = request.form.get("lookup_username", "").strip()

                if not service or not username:
                    raise ValueError("Service and username are required for lookup.")

                password = credential_demo.lookup_password(service, username)
                context["lookup_result"] = {
                    "service": service,
                    "username": username,
                    "password": password,
                }

            elif action == "breach":
                password = request.form.get("breach_password", "").strip()
                if not password:
                    raise ValueError("Enter a password value to compute its preimage.")

                preimage = sorted(credential_demo.preimage(password))
                inverse_account = None
                inverse_error = None

                try:
                    inverse_account = credential_demo.inverse(password)
                except ValueError as exc:
                    inverse_error = str(exc)

                context["breach_result"] = {
                    "password": password,
                    "preimage": preimage,
                    "inverse_account": inverse_account,
                    "inverse_error": inverse_error,
                }

            elif action == "reset":
                credential_demo = CredentialMappingDemo()
                context["message"] = "Reset the demo to the empty function f : A -> P."

            elif action == "sample":
                credential_demo = build_sample_demo()
                context["message"] = "Loaded a sample dataset with one reused password."

            else:
                raise ValueError("Unknown action.")

        except ValueError as exc:
            context["error"] = str(exc)

    return render_template("index.html", **build_view_model(), **context)


if __name__ == "__main__":
    app.run(debug=True)
