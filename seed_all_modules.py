from app import create_app, db
from app.models import Module, Scenario

app = create_app()

# Data for Modules 2-6
modules_data = {
    "Privacy & Personal Exposure": [
        {
            "text": "You are applying for a new job and the recruiter asks for your social media handles. What is the safest approach?",
            "opt_a": "Give them all your accounts, even your private ones.",
            "opt_b": "Provide only your professional LinkedIn profile and ensure your other accounts are set to private.",
            "opt_c": "Create a fake profile to give them.",
            "opt_d": "Refuse to provide any information.",
            "correct": "B",
            "exp_correct": "Separating professional and personal digital footprints is a key privacy control.",
            "exp_incorrect": "Sharing private accounts exposes personal data to strangers."
        },
        {
            "text": "You see a post on Facebook from a friend saying 'Check out this video of you!' with a link. What should you do?",
            "opt_a": "Click the link immediately to see the video.",
            "opt_b": "Message the friend on a different platform to ask if they actually sent it.",
            "opt_c": "Share the link with other friends.",
            "opt_d": "Click the link and enter your Facebook password to view it.",
            "correct": "B",
            "exp_correct": "This is a common phishing tactic. Verifying through a separate channel prevents credential theft.",
            "exp_incorrect": "Clicking unknown links from friends (whose accounts may be compromised) is a major privacy risk."
        },
        {
            "text": "Which of the following is the best practice for location services on your smartphone?",
            "opt_a": "Leave location on for all apps so they work better.",
            "opt_b": "Turn location off completely and never use it.",
            "opt_c": "Only grant location access to apps that strictly need it (like Maps) and set others to 'While Using'.",
            "opt_d": "Share your location publicly on social media.",
            "correct": "C",
            "exp_correct": "Least privilege applies to app permissions too. Only give access when necessary.",
            "exp_incorrect": "Broad location access allows apps to track your movements unnecessarily."
        }
    ],
    "Phishing & Social Engineering": [
        {
            "text": "You receive an email from 'IT Support' asking you to click a link to verify your password or your account will be deleted. What is this called?",
            "opt_a": "A software update.",
            "opt_b": "Phishing / Urgency-based social engineering.",
            "opt_c": "Two-factor authentication.",
            "opt_d": "A routine security check.",
            "correct": "B",
            "exp_correct": "Attackers use urgency and fear to bypass your logical thinking. This is a classic phishing lure.",
            "exp_incorrect": "Legitimate IT departments will never ask for your password via email."
        },
        {
            "text": "You get a text message saying your package delivery failed and asking you to pay a small fee via a link. What should you do?",
            "opt_a": "Pay the fee immediately to get your package.",
            "opt_b": "Ignore the text and check the official delivery company's website directly.",
            "opt_c": "Reply to the text with your credit card number.",
            "opt_d": "Forward the text to all your contacts.",
            "correct": "B",
            "exp_correct": "Smishing (SMS phishing) is common. Always verify through official channels, not links in texts.",
            "exp_incorrect": "Clicking links in unsolicited texts is a primary way malware and theft occur."
        },
        {
            "text": "A stranger on LinkedIn messages you offering a high-paying job with very little interview process. They ask for your bank details to 'set up payroll'. This is likely:",
            "opt_a": "A great opportunity.",
            "opt_b": "A recruitment scam / social engineering attack.",
            "opt_c": "Standard HR procedure.",
            "opt_d": "A test from your current employer.",
            "correct": "B",
            "exp_correct": "Too-good-to-be-true offers with rushed financial requests are major red flags for fraud.",
            "exp_incorrect": "Legitimate employers do not ask for bank details before a formal contract and interview process."
        }
    ],
    "MFA & Account Security": [
        {
            "text": "Why is Multi-Factor Authentication (MFA) important?",
            "opt_a": "It makes your password longer.",
            "opt_b": "It adds a second layer of defense, so even if your password is stolen, attackers can't easily log in.",
            "opt_c": "It prevents you from forgetting your password.",
            "opt_d": "It makes your account load faster.",
            "correct": "B",
            "exp_correct": "MFA mitigates the risk of credential theft by requiring a second factor (like a code or biometric).",
            "exp_incorrect": "MFA doesn't change your password; it adds a separate verification step."
        },
        {
            "text": "Which MFA method is generally considered the most secure?",
            "opt_a": "SMS text message codes.",
            "opt_b": "Email codes.",
            "opt_c": "Authenticator app (e.g., Google Authenticator) or hardware key (e.g., YubiKey).",
            "opt_d": "Security questions (e.g., mother's maiden name).",
            "correct": "C",
            "exp_correct": "Authenticator apps and hardware keys are resistant to SIM-swapping and interception attacks.",
            "exp_incorrect": "SMS and email can be intercepted. Security questions are often guessable."
        },
        {
            "text": "You receive a login alert email for your account from a device you don't recognize. What should you do first?",
            "opt_a": "Ignore it.",
            "opt_b": "Click the link in the email to 'secure' your account.",
            "opt_c": "Go directly to the service's official website (not via the email link) and change your password/check active sessions.",
            "opt_d": "Reply to the email asking who it is.",
            "correct": "C",
            "exp_correct": "Always navigate directly to the service. The email itself could be a phishing attempt.",
            "exp_incorrect": "Clicking links in alert emails can lead to fake login pages."
        }
    ],
    "Device & Software Security": [
        {
            "text": "Why is it important to install software updates promptly?",
            "opt_a": "To get new emojis.",
            "opt_b": "Updates often contain security patches for known vulnerabilities that hackers are actively exploiting.",
            "opt_c": "To make your device slower.",
            "opt_d": "It's not important; you can wait a year.",
            "correct": "B",
            "exp_correct": "Unpatched software is one of the most common entry points for malware and ransomware.",
            "exp_incorrect": "Delaying updates leaves your device exposed to known threats."
        },
        {
            "text": "You are working at a coffee shop on public Wi-Fi. What is the safest way to access your bank account?",
            "opt_a": "Just log in normally.",
            "opt_b": "Use your mobile data (4G/5G) or a trusted VPN instead of the public Wi-Fi.",
            "opt_c": "Ask the barista for the Wi-Fi password again.",
            "opt_d": "Turn off your screen while logging in.",
            "correct": "B",
            "exp_correct": "Public Wi-Fi is often unencrypted. Mobile data or a VPN encrypts your traffic.",
            "exp_incorrect": "Public Wi-Fi allows attackers on the same network to intercept your data."
        },
        {
            "text": "Your phone asks for permission to access your Contacts for a simple flashlight app. What should you do?",
            "opt_a": "Allow it.",
            "opt_b": "Deny the permission. A flashlight app has no legitimate need for your contacts.",
            "opt_c": "Allow it only while using the app.",
            "opt_d": "Uninstall the app immediately.",
            "correct": "B",
            "exp_correct": "This violates the principle of least privilege. Denying unnecessary permissions protects your data.",
            "exp_incorrect": "Granting excessive permissions allows apps to harvest your personal data."
        }
    ],
    "Backup & Data Protection": [
        {
            "text": "What is the 3-2-1 backup rule?",
            "opt_a": "3 passwords, 2 usernames, 1 email.",
            "opt_b": "3 copies of data, on 2 different media types, with 1 copy offsite (e.g., cloud).",
            "opt_c": "Backup every 3 days, 2 times a day, 1 hour apart.",
            "opt_d": "3 backups, 2 friends, 1 family member.",
            "correct": "B",
            "exp_correct": "The 3-2-1 rule ensures redundancy against hardware failure, theft, and disasters.",
            "exp_incorrect": "Without offsite backups, a local disaster (fire/theft) can destroy all your data."
        },
        {
            "text": "Your laptop is stolen. What feature would best protect the data on its hard drive?",
            "opt_a": "A strong login password.",
            "opt_b": "Full Disk Encryption (e.g., BitLocker, FileVault).",
            "opt_c": "Hiding files in a secret folder.",
            "opt_d": "Changing your Wi-Fi password.",
            "correct": "B",
            "exp_correct": "Encryption scrambles the data so it cannot be read without the decryption key, even if the drive is removed.",
            "exp_incorrect": "Login passwords can be bypassed if the physical drive is accessed directly."
        },
        {
            "text": "How often should you test your backups?",
            "opt_a": "Never, once you set it up it works forever.",
            "opt_b": "Regularly (e.g., quarterly) to ensure you can actually restore data when needed.",
            "opt_c": "Only after you lose data.",
            "opt_d": "Once every 10 years.",
            "correct": "B",
            "exp_correct": "An untested backup is not a backup. Corruption or configuration changes can break backups silently.",
            "exp_incorrect": "Waiting until a crisis to test your backup often results in discovering it failed."
        }
    ]
}

with app.app_context():
    count = 0
    for title, scenarios in modules_data.items():
        module = Module.query.filter_by(title=title).first()
        if module:
            for s in scenarios:
                if not Scenario.query.filter_by(scenario_text=s["text"]).first():
                    db.session.add(Scenario(
                        module_id=module.id, scenario_text=s["text"],
                        option_a=s["opt_a"], option_b=s["opt_b"], option_c=s["opt_c"], option_d=s["opt_d"],
                        correct_option=s["correct"], explanation_correct=s["exp_correct"], explanation_incorrect=s["exp_incorrect"]
                    ))
                    count += 1
    db.session.commit()
    print(f"Seeded {count} new scenarios across 5 modules!")
