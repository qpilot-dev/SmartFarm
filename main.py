import json
import subprocess
import sys
import tkinter as tk

from pathlib import Path
from tkinter import messagebox, scrolledtext

from rich.console import Console


# ==================================================
# CONFIGURATION
# ==================================================

console = Console()

PROJECT_ROOT = Path(__file__).resolve().parent

TRAINING_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "training"
    / "examples.json"
)

QUERY_PLANNER_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "training"
    / "query_planner_examples.json"
)



# ==================================================
# MODULE A
# ==================================================

def run_module_a():

    subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "analytics/dashboard/app.py"
        ],
        cwd=PROJECT_ROOT,
        creationflags=subprocess.CREATE_NO_WINDOW
        if sys.platform == "win32"
        else 0
    )


# ==================================================
# MODULE B
# ==================================================

def run_module_b():

    window = tk.Toplevel()

    window.title(
        "SmartFarm — Module B — Bot IA"
    )

    window.geometry(
        "850x650"
    )

    window.minsize(
        700,
        500
    )

    window.configure(
        bg="#111827"
    )

    # --------------------------------------------------
    # EN-TÊTE
    # --------------------------------------------------

    header = tk.Frame(
        window,
        bg="#0891b2",
        padx=20,
        pady=15
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="🤖 Module B — Bot IA Générative",
        font=("Segoe UI", 20, "bold"),
        fg="white",
        bg="#0891b2"
    ).pack(
        anchor="w"
    )

    tk.Label(
        header,
        text="SmartFarm AI Assistant",
        font=("Segoe UI", 10),
        fg="#cffafe",
        bg="#0891b2"
    ).pack(
        anchor="w",
        pady=(4, 0)
    )

    # --------------------------------------------------
    # CONSOLE TKINTER
    # --------------------------------------------------

    output = scrolledtext.ScrolledText(
        window,
        wrap="word",
        font=("Consolas", 11),
        bg="#0f172a",
        fg="#e5e7eb",
        insertbackground="white",
        relief="flat",
        padx=15,
        pady=15
    )

    output.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(20, 10)
    )

    output.insert(
        tk.END,
        "Module B — Bot IA Générative\n"
        "========================================\n\n"
        "✓ Bot prêt.\n\n"
        "Écrivez votre question ci-dessous.\n\n"
    )

    # --------------------------------------------------
    # SAISIE
    # --------------------------------------------------

    input_frame = tk.Frame(
        window,
        bg="#111827",
        padx=20,
        pady=15
    )

    input_frame.pack(
        fill="x"
    )

    question_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 12),
        bg="white",
        fg="#111827"
    )

    question_entry.pack(
        side="left",
        fill="x",
        expand=True,
        ipady=8
    )

    # --------------------------------------------------
    # BOUTON ENVOYER
    # --------------------------------------------------

    def send_question():

        question = (
            question_entry
            .get()
            .strip()
        )

        if not question:
            return

        if question.lower() == "quitter":

            window.destroy()

            return

        question_entry.delete(
            0,
            tk.END
        )

        output.insert(
            tk.END,
            f"> {question}\n\n"
        )

        output.see(
            tk.END
        )

        window.update_idletasks()

        try:

            from ai_bot.bot import handle_question

            answer = handle_question(
                question
            )

            output.insert(
                tk.END,
                "Réponse :\n",
                ("answer",)
            )

            output.insert(
                tk.END,
                f"{answer}\n\n"
            )

        except Exception as e:

            output.insert(
                tk.END,
                f"Erreur : {e}\n\n"
            )

        output.see(
            tk.END
        )

    output.tag_config(
        "answer",
        foreground="#22d3ee"
    )

    send_button = tk.Button(
        input_frame,
        text="Envoyer",
        font=("Segoe UI", 11, "bold"),
        bg="#0891b2",
        fg="white",
        activebackground="#0e7490",
        activeforeground="white",
        relief="flat",
        padx=20,
        pady=8,
        command=send_question
    )

    send_button.pack(
        side="right",
        padx=(10, 0)
    )

    question_entry.bind(
        "<Return>",
        lambda event: send_question()
    )

    question_entry.focus_set()


# ==================================================
# MODULE C
# ==================================================

def run_module_c():

    subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "security/dashboard.py"
        ],
        cwd=PROJECT_ROOT,
        creationflags=subprocess.CREATE_NO_WINDOW
        if sys.platform == "win32"
        else 0
    )


# ==================================================
# MODE UTILISATEUR
# ==================================================

def run_user_mode():

    window = tk.Toplevel()

    window.title(
        "SmartFarm — Mode Utilisateur"
    )

    window.geometry(
        "600x450"
    )

    window.resizable(
        False,
        False
    )

    window.configure(
        bg="#111827"
    )

    # --------------------------------------------------
    # TITRE
    # --------------------------------------------------

    tk.Label(
        window,
        text="👤 Mode Utilisateur",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#111827"
    ).pack(
        pady=(45, 10)
    )

    tk.Label(
        window,
        text="Sélectionnez un module :",
        font=("Segoe UI", 12),
        fg="#9ca3af",
        bg="#111827"
    ).pack(
        pady=(0, 25)
    )

    # --------------------------------------------------
    # MODULE A
    # --------------------------------------------------

    tk.Button(
        window,
        text="📊  Module A — Données & ML",
        font=("Segoe UI", 13, "bold"),
        width=30,
        height=2,
        bg="#16a34a",
        fg="white",
        activebackground="#15803d",
        activeforeground="white",
        relief="flat",
        command=run_module_a
    ).pack(
        pady=7
    )

    # --------------------------------------------------
    # MODULE B
    # --------------------------------------------------

    tk.Button(
        window,
        text="🤖  Module B — Bot IA",
        font=("Segoe UI", 13, "bold"),
        width=30,
        height=2,
        bg="#0891b2",
        fg="white",
        activebackground="#0e7490",
        activeforeground="white",
        relief="flat",
        command=run_module_b
    ).pack(
        pady=7
    )

    # --------------------------------------------------
    # MODULE C
    # --------------------------------------------------

    tk.Button(
        window,
        text="🔐  Module C — Sécurité",
        font=("Segoe UI", 13, "bold"),
        width=30,
        height=2,
        bg="#dc2626",
        fg="white",
        activebackground="#b91c1c",
        activeforeground="white",
        relief="flat",
        command=run_module_c
    ).pack(
        pady=7
    )

    # --------------------------------------------------
    # RETOUR
    # --------------------------------------------------

    tk.Button(
        window,
        text="❌  Retour",
        font=("Segoe UI", 11),
        width=20,
        bg="#374151",
        fg="white",
        activebackground="#4b5563",
        activeforeground="white",
        relief="flat",
        command=window.destroy
    ).pack(
        pady=(20, 10)
    )


# ==================================================
# CHARGER LES EXEMPLES
# ==================================================

def load_training_examples():

    if not TRAINING_DATA_PATH.exists():
        return []

    try:

        with open(
            TRAINING_DATA_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        if not isinstance(data, list):
            return []

        return data

    except Exception as e:

        messagebox.showerror(
            "Erreur",
            f"Impossible de charger les exemples :\n\n{e}"
        )

        return []

# ==================================================
# CHARGER LES EXEMPLES QUERY PLANNER
# ==================================================

def load_query_planner_examples():

    if not QUERY_PLANNER_DATA_PATH.exists():
        return []

    try:

        with open(
            QUERY_PLANNER_DATA_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        if not isinstance(data, list):
            return []

        return data

    except Exception as e:

        messagebox.showerror(
            "Erreur",
            f"Impossible de charger les exemples du Query Planner :\n\n{e}"
        )

        return []



# ==================================================
# ENREGISTRER LES EXEMPLES
# ==================================================

def save_training_examples(examples):

    TRAINING_DATA_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        TRAINING_DATA_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            examples,
            f,
            ensure_ascii=False,
            indent=4
        )

# ==================================================
# ENREGISTRER LES EXEMPLES QUERY PLANNER
# ==================================================

def save_query_planner_examples(examples):

    QUERY_PLANNER_DATA_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        QUERY_PLANNER_DATA_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            examples,
            f,
            ensure_ascii=False,
            indent=4
        )


# ==================================================
# MODE PROGRAMMEUR
# ==================================================

def run_programmer_mode():

    window = tk.Toplevel()

    window.title(
        "SmartFarm — Mode Programmeur"
    )

    window.geometry(
        "600x450"
    )

    window.resizable(
        False,
        False
    )

    window.configure(
        bg="#111827"
    )

    # --------------------------------------------------
    # TITRE
    # --------------------------------------------------

    tk.Label(
        window,
        text="👨‍💻 Mode Programmeur",
        font=("Segoe UI", 25, "bold"),
        fg="white",
        bg="#111827"
    ).pack(
        pady=(45, 10)
    )

    tk.Label(
        window,
        text="Que souhaitez-vous vérifier ?",
        font=("Segoe UI", 12),
        fg="#9ca3af",
        bg="#111827"
    ).pack(
        pady=(0, 25)
    )

    # --------------------------------------------------
    # VALIDER LES RÉPONSES
    # --------------------------------------------------

    tk.Button(
        window,
        text="📝  Valider les réponses",
        font=("Segoe UI", 13, "bold"),
        width=30,
        height=2,
        bg="#16a34a",
        fg="white",
        activebackground="#15803d",
        activeforeground="white",
        relief="flat",
        command=run_response_validation
    ).pack(
        pady=8
    )

    # --------------------------------------------------
    # VALIDER QUERY PLANNER
    # --------------------------------------------------

    tk.Button(
        window,
        text="🧠  Valider Query Planner",
        font=("Segoe UI", 13, "bold"),
        width=30,
        height=2,
        bg="#7c3aed",
        fg="white",
        activebackground="#6d28d9",
        activeforeground="white",
        relief="flat",
        command=run_query_planner_validation
    ).pack(
        pady=8
    )

    # --------------------------------------------------
    # FERMER
    # --------------------------------------------------

    tk.Button(
        window,
        text="❌  Fermer",
        font=("Segoe UI", 11),
        width=20,
        bg="#374151",
        fg="white",
        activebackground="#4b5563",
        activeforeground="white",
        relief="flat",
        command=window.destroy
    ).pack(
        pady=(25, 10)
    )


# ==================================================
# VALIDATION QUERY PLANNER
# ==================================================

def run_query_planner_validation():

    examples = load_query_planner_examples()

    if not examples:

        messagebox.showinfo(
            "Query Planner",
            "Aucun exemple de Query Planner à vérifier."
        )

        return

    current_index = 0

    # --------------------------------------------------
    # FENÊTRE
    # --------------------------------------------------

    window = tk.Toplevel()

    window.title(
        "SmartFarm — Validation Query Planner"
    )

    window.state("zoomed")

    # --------------------------------------------------
    # EN-TÊTE
    # --------------------------------------------------

    header = tk.Frame(
        window,
        bg="#202938",
        padx=20,
        pady=15
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="🧠 Validation Query Planner",
        font=("Segoe UI", 20, "bold"),
        fg="white",
        bg="#202938"
    ).pack(
        anchor="w"
    )

    counter = tk.Label(
        header,
        font=("Segoe UI", 11),
        fg="#cbd5e1",
        bg="#202938"
    )

    counter.pack(
        anchor="w",
        pady=(5, 0)
    )

    # --------------------------------------------------
    # CONTENEUR
    # --------------------------------------------------

    content = tk.Frame(
        window,
        padx=20,
        pady=15
    )

    content.pack(
        fill="both",
        expand=True
    )

    # --------------------------------------------------
    # QUESTION
    # --------------------------------------------------

    tk.Label(
        content,
        text="Question de l'utilisateur",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    question_text = tk.Text(
        content,
        height=3,
        wrap="word",
        font=("Consolas", 11)
    )

    question_text.pack(
        fill="x",
        pady=(5, 15)
    )

    # --------------------------------------------------
    # QUERY PLAN GÉNÉRÉ
    # --------------------------------------------------

    tk.Label(
        content,
        text="Query Plan généré",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    generated_text = scrolledtext.ScrolledText(
        content,
        height=12,
        wrap="none",
        font=("Consolas", 10),
        bg="#f1f5f9"
    )

    generated_text.pack(
        fill="both",
        expand=True,
        pady=(5, 15)
    )

    # --------------------------------------------------
    # QUERY PLAN CORRECT
    # --------------------------------------------------

    tk.Label(
        content,
        text="Query Plan correct / validé",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    correct_text = scrolledtext.ScrolledText(
        content,
        height=12,
        wrap="none",
        font=("Consolas", 10)
    )

    correct_text.pack(
        fill="both",
        expand=True,
        pady=(5, 15)
    )

    # --------------------------------------------------
    # ÉTAT
    # --------------------------------------------------

    status = tk.Label(
        content,
        font=("Segoe UI", 10, "bold")
    )

    status.pack(
        anchor="w",
        pady=(0, 10)
    )

    # --------------------------------------------------
    # FONCTIONS
    # --------------------------------------------------

    def clear_text(widget):

        widget.delete(
            "1.0",
            tk.END
        )


    def insert_text(widget, text):

        clear_text(widget)

        widget.insert(
            "1.0",
            text
        )


    def show_example():

        example = examples[current_index]

        counter.config(
            text=(
                f"Exemple "
                f"{current_index + 1} "
                f"sur {len(examples)}"
            )
        )

        insert_text(
            question_text,
            example.get(
                "question",
                ""
            )
        )

        generated_plan = example.get(
            "generated_query_plan",
            example.get("query_plan", {})
        )

        insert_text(
            generated_text,
            json.dumps(
                generated_plan,
                ensure_ascii=False,
                indent=4
            )
        )

        correct_plan = example.get(
            "correct_query_plan"
        )

        if correct_plan:

            insert_text(
                correct_text,
                json.dumps(
                    correct_plan,
                    ensure_ascii=False,
                    indent=4
                )
            )

        else:

            insert_text(
                correct_text,
                ""
            )

        if example.get(
            "validated",
            False
        ):

            status.config(
                text="✓ Query Plan validé",
                fg="#15803d"
            )

        else:

            status.config(
                text="⚠ Query Plan en attente de validation",
                fg="#d97706"
            )


    def save_current_example():

        example = examples[current_index]

        correct_text_value = (
            correct_text
            .get(
                "1.0",
                tk.END
            )
            .strip()
        )

        if not correct_text_value:

            correct_plan = example.get(
                "generated_query_plan",
                {}
            )

        else:

            try:

                correct_plan = json.loads(
                    correct_text_value
                )

            except json.JSONDecodeError as e:

                messagebox.showerror(
                    "JSON invalide",
                    f"Le Query Plan ne contient pas de JSON valide.\n\n{e}"
                )

                return


        example["correct_query_plan"] = (
            correct_plan
        )

        example["validated"] = True

        save_query_planner_examples(
            examples
        )

        status.config(
            text="✓ Query Plan validé et enregistré",
            fg="#15803d"
        )

        messagebox.showinfo(
            "Enregistrement",
            "Le Query Plan a été validé correctement."
        )


    def next_example():

        nonlocal current_index

        if current_index >= len(examples) - 1:

            messagebox.showinfo(
                "Exemples",
                "Il s'agit du dernier exemple."
            )

            return

        current_index += 1

        show_example()


    def previous_example():

        nonlocal current_index

        if current_index <= 0:

            messagebox.showinfo(
                "Exemples",
                "Il s'agit du premier exemple."
            )

            return

        current_index -= 1

        show_example()


    # --------------------------------------------------
    # BOUTONS
    # --------------------------------------------------

    buttons = tk.Frame(
        content
    )

    buttons.pack(
        fill="x"
    )

    tk.Button(
        buttons,
        text="← Précédent",
        command=previous_example,
        width=15
    ).pack(
        side="left"
    )

    tk.Button(
        buttons,
        text="Suivant →",
        command=next_example,
        width=15
    ).pack(
        side="left",
        padx=10
    )

    tk.Button(
        buttons,
        text="✓ Valider Query Plan",
        command=save_current_example,
        width=22,
        bg="#7c3aed",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(
        side="right"
    )

    # --------------------------------------------------
    # AFFICHER LE PREMIER EXEMPLE
    # --------------------------------------------------

    show_example()


def run_response_validation():

    examples = load_training_examples()

    if not examples:

        messagebox.showinfo(
            "Mode Programmeur",
            "Aucun exemple d'entraînement à vérifier."
        )

        return

    current_index = 0

    # --------------------------------------------------
    # FENÊTRE
    # --------------------------------------------------

    window = tk.Toplevel()

    window.title(
        "SmartFarm — Mode Programmeur"
    )

    window.state("zoomed")

    # --------------------------------------------------
    # EN-TÊTE
    # --------------------------------------------------

    header = tk.Frame(
        window,
        bg="#202938",
        padx=20,
        pady=15
    )

    header.pack(
        fill="x"
    )

    title = tk.Label(
        header,
        text="👨‍💻 Mode Programmeur",
        font=("Segoe UI", 20, "bold"),
        fg="white",
        bg="#202938"
    )

    title.pack(
        anchor="w"
    )

    counter = tk.Label(
        header,
        font=("Segoe UI", 11),
        fg="#cbd5e1",
        bg="#202938"
    )

    counter.pack(
        anchor="w",
        pady=(5, 0)
    )

    # --------------------------------------------------
    # CONTENEUR
    # --------------------------------------------------

    content = tk.Frame(
        window,
        padx=20,
        pady=15
    )

    content.pack(
        fill="both",
        expand=True
    )

    # --------------------------------------------------
    # QUESTION
    # --------------------------------------------------

    tk.Label(
        content,
        text="Question de l'utilisateur",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    question_text = tk.Text(
        content,
        height=3,
        wrap="word",
        font=("Consolas", 11)
    )

    question_text.pack(
        fill="x",
        pady=(5, 15)
    )

    # --------------------------------------------------
    # SQL
    # --------------------------------------------------

    tk.Label(
        content,
        text="SQL générée",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    sql_text = tk.Text(
        content,
        height=5,
        wrap="word",
        font=("Consolas", 10),
        bg="#f1f5f9"
    )

    sql_text.pack(
        fill="x",
        pady=(5, 15)
    )

    # --------------------------------------------------
    # RÉPONSE GÉNÉRÉE
    # --------------------------------------------------

    tk.Label(
        content,
        text="Réponse générée par SmartFarm",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    generated_text = scrolledtext.ScrolledText(
        content,
        height=7,
        wrap="word",
        font=("Segoe UI", 11),
        bg="#f8fafc"
    )

    generated_text.pack(
        fill="both",
        expand=True,
        pady=(5, 15)
    )

    # --------------------------------------------------
    # RÉPONSE CORRECTE
    # --------------------------------------------------

    tk.Label(
        content,
        text="Réponse correcte / validée",
        font=("Segoe UI", 11, "bold")
    ).pack(
        anchor="w"
    )

    correct_text = scrolledtext.ScrolledText(
        content,
        height=7,
        wrap="word",
        font=("Segoe UI", 11)
    )

    correct_text.pack(
        fill="both",
        expand=True,
        pady=(5, 15)
    )

    # --------------------------------------------------
    # ÉTAT
    # --------------------------------------------------

    status = tk.Label(
        content,
        font=("Segoe UI", 10, "bold")
    )

    status.pack(
        anchor="w",
        pady=(0, 10)
    )

    # --------------------------------------------------
    # FONCTIONS
    # --------------------------------------------------

    def clear_text(widget):

        widget.delete(
            "1.0",
            tk.END
        )


    def insert_text(widget, text):

        clear_text(widget)

        widget.insert(
            "1.0",
            text
        )


    def show_example():

        example = examples[current_index]

        counter.config(
            text=(
                f"Exemple "
                f"{current_index + 1} "
                f"sur {len(examples)}"
            )
        )

        insert_text(
            question_text,
            example.get(
                "question",
                ""
            )
        )

        insert_text(
            sql_text,
            example.get(
                "sql",
                ""
            )
        )

        insert_text(
            generated_text,
            example.get(
                "generated_answer",
                ""
            )
        )

        insert_text(
            correct_text,
            example.get(
                "correct_answer",
                ""
            )
        )

        if example.get(
            "validated",
            False
        ):

            status.config(
                text="✓ Exemple validé",
                fg="#15803d"
            )

        else:

            status.config(
                text="⚠ Exemple en attente de validation",
                fg="#d97706"
            )


    def save_current_example():

        example = examples[current_index]

        correct_answer = (
            correct_text
            .get(
                "1.0",
                tk.END
            )
            .strip()
        )

        if not correct_answer:

            correct_answer = example.get(
                "generated_answer",
                ""
            )

        example["correct_answer"] = (
            correct_answer
        )

        example["validated"] = True

        save_training_examples(
            examples
        )

        status.config(
            text="✓ Exemple validé et enregistré",
            fg="#15803d"
        )

        messagebox.showinfo(
            "Enregistrement",
            "L'exemple a été correctement validé."
        )


    def next_example():

        nonlocal current_index

        if current_index >= len(examples) - 1:

            messagebox.showinfo(
                "Exemples",
                "Il s'agit du dernier exemple."
            )

            return

        current_index += 1

        show_example()


    def previous_example():

        nonlocal current_index

        if current_index <= 0:

            messagebox.showinfo(
                "Exemples",
                "Il s'agit du premier exemple."
            )

            return

        current_index -= 1

        show_example()


    # --------------------------------------------------
    # BOUTONS
    # --------------------------------------------------

    buttons = tk.Frame(
        content
    )

    buttons.pack(
        fill="x"
    )

    tk.Button(
        buttons,
        text="← Précédent",
        command=previous_example,
        width=15
    ).pack(
        side="left"
    )

    tk.Button(
        buttons,
        text="Suivant →",
        command=next_example,
        width=15
    ).pack(
        side="left",
        padx=10
    )

    tk.Button(
        buttons,
        text="✓ Valider l'exemple",
        command=save_current_example,
        width=20,
        bg="#16a34a",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(
        side="right"
    )

    # --------------------------------------------------
    # AFFICHER LE PREMIER EXEMPLE
    # --------------------------------------------------

    show_example()


# ==================================================
# FENÊTRE PRINCIPALE
# ==================================================

def create_main_window():

    root = tk.Tk()

    root.title(
        "SmartFarm Data Platform"
    )

    root.state("zoomed")

    root.configure(
        bg="#111827"
    )

    # --------------------------------------------------
    # TITRE
    # --------------------------------------------------

    title = tk.Label(
        root,
        text="🌱 SmartFarm",
        font=("Segoe UI", 28, "bold"),
        fg="white",
        bg="#111827"
    )

    title.pack(
        pady=(50, 5)
    )

    subtitle = tk.Label(
        root,
        text="Data Platform & AI Engineering",
        font=("Segoe UI", 13),
        fg="#9ca3af",
        bg="#111827"
    )

    subtitle.pack(
        pady=(0, 35)
    )

    # --------------------------------------------------
    # MODE UTILISATEUR
    # --------------------------------------------------

    user_button = tk.Button(
        root,
        text="👤  Mode Utilisateur",
        font=("Segoe UI", 13, "bold"),
        width=28,
        height=2,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        relief="flat",
        command=run_user_mode
    )

    user_button.pack(
        pady=8
    )

    # --------------------------------------------------
    # MODE PROGRAMMEUR
    # --------------------------------------------------

    programmer_button = tk.Button(
        root,
        text="👨‍💻  Mode Programmeur",
        font=("Segoe UI", 13, "bold"),
        width=28,
        height=2,
        bg="#7c3aed",
        fg="white",
        activebackground="#6d28d9",
        activeforeground="white",
        relief="flat",
        command=run_programmer_mode
    )

    programmer_button.pack(
        pady=8
    )

    # --------------------------------------------------
    # QUITTER
    # --------------------------------------------------

    exit_button = tk.Button(
        root,
        text="❌  Quitter",
        font=("Segoe UI", 11),
        width=20,
        bg="#374151",
        fg="white",
        activebackground="#4b5563",
        activeforeground="white",
        relief="flat",
        command=root.destroy
    )

    exit_button.pack(
        pady=(25, 10)
    )

    return root


# ==================================================
# MAIN
# ==================================================

def main():

    root = create_main_window()

    root.mainloop()


if __name__ == "__main__":
    main()

