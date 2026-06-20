"""
faq_data.py

Contains the knowledge base for the Tech Support FAQ Chatbot.
Each entry has a list of representative "questions" (so the matcher
has more phrasings to compare against) and a single canonical "answer".

Feel free to add, edit, or remove entries — the chatbot automatically
adapts to whatever is in this list.
"""

FAQS = [
    {
        "questions": [
            "How do I reset my password?",
            "I forgot my password, what do I do?",
            "How can I change my password?",
            "Password reset not working",
            "I can't remember my password",
            "Reset password link not received",
            "How to set a new password",
            "I'm locked out of my account",
        ],
        "answer": (
            "To reset your password, go to the Login page and click 'Forgot Password'. "
            "Enter your registered email address, and we'll send you a secure link to "
            "create a new password. The link expires after 30 minutes for security reasons."
        ),
    },
    {
        "questions": [
            "How do I contact customer support?",
            "What is your support email?",
            "How can I talk to a human agent?",
            "Is there a phone number for support?",
            "I need to speak to someone",
            "How do I raise a support ticket?",
            "What are your support hours?",
            "Can I get live chat help?",
        ],
        "answer": (
            "You can reach our support team via email at support@example.com, or use the "
            "in-app live chat available Monday-Friday, 9 AM to 6 PM. For urgent issues, "
            "call our helpline at +1-800-555-0199."
        ),
    },
    {
        "questions": [
            "What are your subscription plans?",
            "How much does the premium plan cost?",
            "What is the pricing?",
            "Do you offer a free trial?",
            "How much does it cost per month?",
            "What's included in the pro plan?",
            "Is there a student discount?",
            "What's the difference between free and paid plans?",
        ],
        "answer": (
            "We offer three plans: Free (basic features), Pro ($9.99/month with advanced "
            "tools), and Enterprise (custom pricing for teams). New users get a 14-day free "
            "trial of the Pro plan automatically when they sign up."
        ),
    },
    {
        "questions": [
            "How do I cancel my subscription?",
            "I want to cancel my plan",
            "How to unsubscribe?",
            "Stop my membership",
            "I don't want to renew my subscription",
            "How do I downgrade my plan?",
            "Cancel auto-renewal",
        ],
        "answer": (
            "To cancel your subscription, go to Account Settings > Billing > Manage "
            "Subscription, and click 'Cancel Plan'. You'll continue to have access until "
            "the end of your current billing cycle, and you won't be charged again."
        ),
    },
    {
        "questions": [
            "The app keeps crashing, what should I do?",
            "App is not working properly",
            "How do I fix a crashing app?",
            "The software freezes constantly",
            "App closes by itself",
            "Why does the app keep stopping?",
            "The program won't open",
            "App shows a white screen and crashes",
        ],
        "answer": (
            "If the app keeps crashing, try these steps: 1) Restart the app, 2) Make sure "
            "you're on the latest version, 3) Clear the app cache, 4) Restart your device. "
            "If the issue continues, please contact support with your device model and OS "
            "version so we can investigate further."
        ),
    },
    {
        "questions": [
            "How do I update the software?",
            "Where can I download the latest version?",
            "How to install updates?",
            "Is there a new update available?",
            "How do I check my current version?",
            "The app won't update",
            "Where do I find release notes?",
        ],
        "answer": (
            "The app checks for updates automatically. You can also manually check by going "
            "to Settings > About > Check for Updates. On desktop, download the latest "
            "installer directly from our official website's Downloads page."
        ),
    },
    {
        "questions": [
            "How do I enable two-factor authentication?",
            "What is 2FA and how do I turn it on?",
            "How to make my account more secure?",
            "Set up two factor authentication",
            "How do I add an authenticator app?",
            "Can I use SMS for two factor login?",
            "How do I turn off 2FA?",
        ],
        "answer": (
            "To enable Two-Factor Authentication (2FA), go to Account Settings > Security > "
            "Two-Factor Authentication, and follow the setup steps using an authenticator "
            "app like Google Authenticator or Authy. This adds an extra layer of protection "
            "to your account."
        ),
    },
    {
        "questions": [
            "Is my data safe?",
            "How do you protect my privacy?",
            "What is your data privacy policy?",
            "Do you sell my personal information?",
            "Is the app GDPR compliant?",
            "Where is my data stored?",
            "Do you share my data with third parties?",
        ],
        "answer": (
            "We take data privacy seriously. All data is encrypted both in transit and at "
            "rest, and we never sell your personal information to third parties. You can "
            "review our full privacy policy on our website for complete details."
        ),
    },
    {
        "questions": [
            "How do I delete my account?",
            "I want to permanently remove my account",
            "Delete my profile and data",
            "Close my account",
            "How do I deactivate my account temporarily?",
            "Remove all my information",
        ],
        "answer": (
            "To permanently delete your account, go to Account Settings > Privacy > Delete "
            "Account. This action is irreversible and will erase all your data within 30 "
            "days, in accordance with our data retention policy."
        ),
    },
    {
        "questions": [
            "Which devices and operating systems are supported?",
            "Does this work on Mac?",
            "Is there an app for Android or iOS?",
            "What are the system requirements?",
            "Can I use this on Linux?",
            "Does it work on tablets?",
            "Is there a browser extension?",
        ],
        "answer": (
            "Our software supports Windows 10/11, macOS 11+, and Linux (Ubuntu 20.04+). "
            "Mobile apps are available for both Android (8.0+) and iOS (14+) on their "
            "respective app stores."
        ),
    },
    {
        "questions": [
            "How do I export my data?",
            "Can I download a backup of my files?",
            "How to export reports?",
            "Where is the export button?",
            "Can I export to Excel?",
            "How do I download my activity history?",
        ],
        "answer": (
            "You can export your data anytime by going to Dashboard > Data > Export. "
            "Choose your preferred format (CSV, PDF, or JSON) and the export will be emailed "
            "to you or available for direct download within a few minutes."
        ),
    },
    {
        "questions": [
            "I'm not receiving notifications",
            "How do I turn on email alerts?",
            "Notifications are not working",
            "How to enable push notifications?",
            "Why am I not getting emails from the app?",
            "How do I mute notifications?",
        ],
        "answer": (
            "Check Settings > Notifications to make sure alerts are enabled for the events "
            "you care about. Also verify that notifications for the app are allowed in your "
            "device's system settings, and check your spam folder for email alerts."
        ),
    },
    {
        "questions": [
            "How do I change my email address?",
            "I want to update my account email",
            "How to change registered email",
            "My email address is wrong on my account",
        ],
        "answer": (
            "Go to Account Settings > Profile > Email, enter your new email address, and "
            "click Save. We'll send a verification link to the new email — click it to "
            "confirm the change. Your old email will stay active until verification is complete."
        ),
    },
    {
        "questions": [
            "How do I change my username?",
            "Can I update my display name?",
            "How to edit my profile information?",
            "I want to change my profile picture",
        ],
        "answer": (
            "Go to Account Settings > Profile, where you can edit your username, display "
            "name, and profile picture. Note that usernames can only be changed once every "
            "30 days."
        ),
    },
    {
        "questions": [
            "How do I invite team members?",
            "How to add users to my workspace?",
            "Can I share my account with my team?",
            "How do I manage user permissions?",
        ],
        "answer": (
            "Go to Workspace Settings > Members > Invite, then enter the email addresses of "
            "the people you'd like to add. You can assign roles (Admin, Editor, Viewer) to "
            "control what each member can access."
        ),
    },
    {
        "questions": [
            "What payment methods do you accept?",
            "Can I pay with PayPal?",
            "Do you accept credit cards?",
            "How do I update my billing information?",
        ],
        "answer": (
            "We accept all major credit/debit cards, PayPal, and UPI (for users in India). "
            "You can update your payment method anytime under Account Settings > Billing > "
            "Payment Methods."
        ),
    },
    {
        "questions": [
            "I was charged twice, how do I get a refund?",
            "How do refunds work?",
            "I want my money back",
            "Billing error, charged incorrectly",
        ],
        "answer": (
            "If you've been charged incorrectly, please contact support@example.com with "
            "your transaction ID within 14 days of the charge. Refunds are typically "
            "processed within 5-7 business days back to your original payment method."
        ),
    },
    {
        "questions": [
            "The website is loading very slowly",
            "Why is the app so slow?",
            "How do I fix lag and performance issues?",
            "Pages take too long to load",
        ],
        "answer": (
            "Slow performance is often caused by a poor internet connection, an outdated "
            "browser, or too many cached files. Try clearing your browser cache, closing "
            "unused tabs, or switching to a wired connection. If it persists, let us know "
            "your browser and internet speed so we can dig deeper."
        ),
    },
    {
        "questions": [
            "How do I integrate this with other apps?",
            "Do you have an API?",
            "Can I connect this to Slack or Zapier?",
            "Is there a developer documentation?",
        ],
        "answer": (
            "Yes! We offer a REST API along with ready-made integrations for Slack, Zapier, "
            "and Google Workspace. Full developer documentation, including authentication "
            "and example requests, is available at docs.example.com/api."
        ),
    },
    {
        "questions": [
            "hi",
            "hello",
            "hey there",
            "good morning",
            "is anyone there",
        ],
        "answer": (
            "Hello! 👋 I'm the tech support assistant. You can ask me about things like "
            "password resets, billing, account security, app crashes, or supported devices. "
            "What can I help you with today?"
        ),
    },
    {
        "questions": [
            "thank you",
            "thanks for your help",
            "thanks a lot",
            "that was helpful",
        ],
        "answer": (
            "You're welcome! 😊 Feel free to ask if anything else comes up — I'm happy to help."
        ),
    },
]
