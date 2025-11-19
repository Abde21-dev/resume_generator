from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 👉 À remplacer par l'URL de ton webhook Make
MAKE_WEBHOOK_URL = "https://hook.eu2.make.com/3pasq2nh1lxwdh4xgxyeqrke1aiuvs29"


@app.route("/", methods=["GET", "POST"])
def index():
    success = False
    error = None

    # Listes de choix pour les menus déroulants
    titres = [
        "Et si vous en saviez assez pour gagner en bourse",
        "L’homme le plus riche de Babylone",
        "Miracle Morning",
    ]
    langues = ["Français", "Anglais", "Espagnol"]
    types_resume = ["Synthèse", "Liste à puces"]

    if request.method == "POST":
        email = request.form.get("email")
        titre = request.form.get("titre_livre")
        langue = request.form.get("langue")
        type_resume = request.form.get("type_resume")

        # Vérification des champs
        if not (email and titre and langue and type_resume):
            error = "Merci de remplir tous les champs."
        else:
            payload = {
                "email": email,
                "titre_livre": titre,
                "langue": langue,
                "type_resume": type_resume,
            }

            try:
                # Envoi au webhook Make en JSON
                response = requests.post(MAKE_WEBHOOK_URL, json=payload, timeout=10)

                if 200 <= response.status_code < 300:
                    success = True
                else:
                    error = (
                        f"Erreur lors de l’envoi au webhook (code HTTP {response.status_code})."
                    )
            except Exception as e:
                error = f"Erreur technique lors de l’envoi au webhook : {e}"

    return render_template(
        "index.html",
        success=success,
        error=error,
        titres=titres,
        langues=langues,
        types_resume=types_resume,
    )


if __name__ == "__main__":
    app.run(debug=True)
