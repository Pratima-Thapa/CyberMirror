from app import create_app, db
from app.models import Module, Scenario

app = create_app()

# We will add 3 scenarios for Module 1 (Password Security)
scenarios_data = [
    {
        "module_title": "Password Security",
        "text": "Imagine you use the same password for your email, social media, and online shopping accounts. One day, you discover that the shopping website you use has experienced a data breach. What should you do next?",
        "opt_a": "Keep using the same password because only the shopping website was affected.",
        "opt_b": "Change the password only on the shopping website.",
        "opt_c": "Change the reused password on all affected accounts and use unique passwords going forward.",
        "opt_d": "Ignore the breach unless someone contacts me.",
        "correct": "C",
        "exp_correct": "Reusing passwords creates a risk called credential stuffing. If one site is breached, attackers may try those credentials on other services. Unique passwords help prevent this.",
        "exp_incorrect": "This is unsafe. If one site is breached, attackers will likely try that same password on your email and other accounts. You must change it everywhere."
    },
    {
        "module_title": "Password Security",
        "text": "You need to create a password for a new bank account. Which of the following is the strongest and most secure method?",
        "opt_a": "Using your birthday and name (e.g., John1990).",
        "opt_b": "Using a long passphrase of random words (e.g., Coffee-Train-Galaxy-Blue!).",
        "opt_c": "Using 'Password123!' because it has numbers and symbols.",
        "opt_d": "Using the same password you use for your email but adding a '!' at the end.",
        "correct": "B",
        "exp_correct": "Long passphrases made of random words are hard for computers to crack but easy for humans to remember. This is a recommended security control. But Coffee-Train-Galaxy-Blue! is an example don't exactly use it",
        "exp_incorrect": "Short passwords, common patterns, or slight variations of old passwords are easily guessed by modern hacking tools."
    },
    {
        "module_title": "Password Security",
        "text": "You have 50 different online accounts. How should you manage all your unique, strong passwords without writing them on a sticky note?",
        "opt_a": "Save them all in a text file on your desktop named 'passwords.txt'.",
        "opt_b": "Use a reputable Password Manager.",
        "opt_c": "Use the 'Forgot Password' feature every time you need to log in.",
        "opt_d": "Memorize them all by using the same base password for everything.",
        "correct": "B",
        "exp_correct": "A Password Manager encrypts and stores all your credentials securely. You only need to remember one strong master password.",
        "exp_incorrect": "Text files and sticky notes are easily stolen. 'Forgot Password' is slow and insecure if your email is compromised."
    }
]

with app.app_context():
    for data in scenarios_data:
        # Find the module
        module = Module.query.filter_by(title=data["module_title"]).first()
        if module:
            # Check if scenario already exists to avoid duplicates
            if not Scenario.query.filter_by(scenario_text=data["text"]).first():
                new_scenario = Scenario(
                    module_id=module.id,
                    scenario_text=data["text"],
                    option_a=data["opt_a"],
                    option_b=data["opt_b"],
                    option_c=data["opt_c"],
                    option_d=data["opt_d"],
                    correct_option=data["correct"],
                    explanation_correct=data["exp_correct"],
                    explanation_incorrect=data["exp_incorrect"]
                )
                db.session.add(new_scenario)
    db.session.commit()
    print("Seeded scenarios for Password Security!")
