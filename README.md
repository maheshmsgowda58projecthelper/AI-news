# 📰 AI Tech News Generator

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT-green?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?style=for-the-badge&logo=sqlite)
![ReportLab](https://img.shields.io/badge/PDF-ReportLab-orange?style=for-the-badge)
![SMTP](https://img.shields.io/badge/Email-SMTP-yellow?style=for-the-badge)
![APScheduler](https://img.shields.io/badge/Scheduler-APScheduler-purple?style=for-the-badge)
![uv](https://img.shields.io/badge/Dependency_Manager-uv-6C47FF?style=for-the-badge)

</p>

---

# 📌 Overview

**AI Tech News Generator** is an AI-powered newsletter automation platform that collects the latest Artificial Intelligence news, generates professional summaries using OpenAI, converts them into beautifully formatted PDF newsletters, and delivers them automatically to subscribers via email.

The application supports both **Manual** and **Automatic** newsletter generation modes. Administrators can instantly generate newsletters or schedule daily automated deliveries, while users can subscribe using their name and email to receive curated AI news directly in their inbox.

The project demonstrates the practical use of **Generative AI**, **LLMs**, **automation**, **PDF generation**, **email services**, **scheduling**, and **database management** in a production-style application.

---

# 🚀 Key Features

- 🤖 AI-powered newsletter generation using OpenAI
- 📰 Fetch latest AI & technology news
- 📄 Generate professional PDF newsletters
- 📧 Email newsletters to all subscribers
- 👥 User subscription system
- 🔐 Admin login dashboard
- ⚡ Manual newsletter generation
- ⏰ Automatic scheduled newsletter generation
- 📚 Newsletter history
- 📈 Subscriber management
- 🔔 Success & error notifications
- 🗂 SQLite database
- 🧩 Modular architecture
- 📝 Prompt-based AI customization
- ⚙️ Configurable scheduling
- 📂 Download generated PDFs
- 📊 Dashboard statistics

---

# 🖥 Application Preview

<p align="center">
<img src="assets/user interface.png" width="900">
</p>

The user interface allows visitors to subscribe using their name and email address. Once subscribed, users automatically receive professionally generated AI newsletters directly in their inbox.

---

# 🎯 Problem Statement

Every day hundreds of AI news articles are published across websites like:

- OpenAI
- Google DeepMind
- Anthropic
- Microsoft AI
- Meta AI
- NVIDIA
- Hugging Face
- TechCrunch
- VentureBeat

Reading every article manually is time-consuming and inefficient.

Professionals, developers, researchers, and students often spend hours searching multiple websites to stay updated.

This project solves that problem by automatically collecting AI news, generating concise summaries, creating beautiful PDF newsletters, and emailing them to subscribers.

---

# 💡 Solution

AI Tech News Generator automates the complete newsletter workflow.

```

Latest AI News

      ↓

Collect Articles

      ↓

Generate Newsletter using OpenAI

      ↓

Create Professional PDF

      ↓

Store Newsletter History

      ↓

Send Email to Subscribers

      ↓

Daily Automated Delivery

```

The entire workflow requires minimal human intervention while delivering high-quality newsletters every day.

---

# ✨ Screenshots

## 👤 User Interface

<p align="center">
<img src="assets/user interface.png" width="900">
</p>

Users can subscribe to receive AI newsletters by entering their name and email address.

---

## 🛠 Admin Dashboard

<p align="center">
<img src="assets/admin dash board.png" width="900">
</p>

The admin dashboard provides access to newsletter generation, scheduling, subscriber management, and newsletter history.

---

# 🏗 Project Architecture

```

                    User
                      │
                      ▼
             Streamlit Interface
                      │
                      ▼
             Application Services
                      │
     ┌──────────┬──────────┬──────────┬─────────┐
     ▼          ▼          ▼          ▼         ▼
 News Fetcher  OpenAI   PDF Gen   Scheduler  Database
      └──────────┴──────────┴──────────┴─────────┘
                        │
                        ▼
                    Latest AI News
                        │
                        ▼
                Professional Newsletter
                        │
                        ▼
                    PDF Generation
                        │
                        ▼
                  Email Subscribers

```

---
# 🛠 Technology Stack

| Layer | Technology |
|--------|------------|
| **Frontend** | Streamlit |
| **Backend** | Python |
| **AI Model** | OpenAI GPT |
| **News Search** | Tavily Search API |
| **Database** | SQLite |
| **PDF Generation** | ReportLab |
| **Email Service** | SMTP |
| **Scheduler** | APScheduler |
| **Environment Management** | uv |
| **Configuration** | python-dotenv |
| **Logging** | Python Logging |

---

# 📁 Project Structure

```text
AI-Tech-News-Generator/
│
├── app.py
│
├── backend/
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── state.py
│   ├── utils.py
│   │
│   ├── services/
│   │   ├── news_fetcher.py
│   │   ├── summarizer.py
│   │   ├── email_sender.py
│   │   ├── scheduler.py
│   │   └── pdf/
│   │       ├── pdf_generator.py
│   │       ├── pdf_parser.py
│   │       ├── pdf_sections.py
│   │       ├── pdf_styles.py
│   │       ├── pdf_utils.py
│   │       └── pdf_config.py
│   │
│   └── utilities/
│       ├── logger.py
│       └── error_handler.py
│
├── components/
│
├── pages/
│
├── prompts/
│
├── database/
│
├── generated/
│   ├── newsletters/
│   └── pdfs/
│
├── logs/
│
├── assets/
│   ├── manual newsletter tab.png
│   ├── automatic scheduler tab.png
│   ├── subscribes tab.png
│   ├── History tab.png
│   ├── admin dash board.png
│   ├── user interface.png
│   ├── favicon.ico
│   └── logo.png
│
├── .env.example
├── README.md
├── pyproject.toml
├── uv.lock
└── LICENSE
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/maheshmsgowda58/AI-Tech-News-Generator.git

cd AI-Tech-News-Generator
```

---

## 2️⃣ Create Environment using `uv`

```bash
uv sync
```

This command automatically:

- Creates a virtual environment
- Installs all required dependencies
- Uses versions defined in `pyproject.toml` and `uv.lock`

---

## 3️⃣ Activate the Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key

TAVILY_API_KEY=your_tavily_api_key

SMTP_SERVER=smtp.gmail.com

SMTP_PORT=587

EMAIL_ADDRESS=your_email@gmail.com

EMAIL_PASSWORD=your_app_password
```

---

## 5️⃣ Run the Application

```bash
streamlit run app.py
```

The application will start locally in your browser.

---

# 🚀 How It Works

```text
Start Application

      ↓

Admin Login

      ↓

Choose Mode

      ↓

Fetch Latest AI News

      ↓

Generate Newsletter using OpenAI

      ↓

Generate Professional PDF

      ↓

Save Newsletter History

      ↓

Send Emails

      ↓

  Complete
```

---

# 📬 Manual Newsletter Mode

The administrator can manually generate a newsletter whenever needed.

### Workflow

```text
Admin Dashboard

      ↓

Manual Newsletter Tab

      ↓

Generate Latest AI News

      ↓

Review Generated Newsletter

      ↓

Generate PDF

      ↓

Send Email to Subscribers
```

---

## 📸 Manual Newsletter

<p align="center">
<img src="assets/manual newsletter tab.png" width="900">
</p>

The Manual Newsletter page allows administrators to instantly create and send AI newsletters without waiting for the scheduled automation.

---

# ⏰ Automatic Scheduler Mode

The scheduler automatically generates newsletters at a predefined time.

Supported schedules include:

- Daily
- Weekly
- Monthly

### Workflow

```text
Scheduler Starts

      ↓

Wait Until Scheduled Time

      ↓

Fetch Latest AI News

      ↓

Generate Newsletter

      ↓

  Generate PDF

      ↓

  Send Emails

      ↓

Update History
```

---

## 📸 Automatic Scheduler

<p align="center">
<img src="assets/automatic scheduler tab.png" width="900">
</p>

The Automatic Scheduler enables fully automated newsletter generation and email delivery without requiring manual intervention.

---

# 🔄 End-to-End Workflow

```text
Latest AI News

      ↓

Tavily Search API

      ↓

  OpenAI GPT

      ↓

Professional Newsletter

      ↓

PDF Generation

      ↓

Store History

      ↓

Email Subscribers

      ↓

Daily AI Newsletter Delivered
```

---
# 👥 Subscriber Management

The application provides a dedicated section to manage all newsletter subscribers.

Administrators can:

- View all subscribed users
- Search subscribers
- Remove subscribers
- Prevent duplicate email registrations
- Track subscription records

When a new user subscribes, the system verifies whether the email already exists in the database.

If the email is already registered, the user receives a notification indicating that the email has already been subscribed.

---

## 📸 Subscribers Tab

<p align="center">
<img src="assets/subscribes tab.png" width="900">
</p>

This page displays all registered subscribers and allows administrators to manage newsletter recipients efficiently.

---

# 📜 Newsletter History

Every generated newsletter is automatically stored in the history section.

Stored information includes:

- Newsletter Title
- Generated Date
- Generation Time
- PDF File
- Delivery Status

The history allows administrators to review previously generated newsletters and download PDF copies whenever required.

---

## 📸 History Tab

<p align="center">
<img src="assets/History tab.png" width="900">
</p>

The History page maintains a complete archive of previously generated newsletters, making it easy to revisit and download past reports.

---

# 📄 PDF Newsletter Generation

The application automatically converts AI-generated newsletters into professional PDF reports using **ReportLab**.

Each newsletter includes:

- Cover Title
- Executive Overview
- Latest AI News
- Article Summaries
- Key Insights
- References
- Footer
- Generation Date

The generated PDFs are stored inside:

```text
generated/pdfs/
```

These PDFs can be downloaded directly or sent as email attachments.

---

# 📧 Email Delivery

Once the PDF is generated, the system automatically sends it to all active subscribers.

Each email contains:

- Professional subject line
- Personalized email body
- PDF newsletter attachment

Supported email providers include:

- Gmail SMTP
- Outlook SMTP
- Custom SMTP Servers

### Email Workflow

```text
Load Subscribers

      ↓

Generate Email

      ↓

  Attach PDF

      ↓

Connect SMTP Server

      ↓

  Send Email

      ↓

Update Delivery Status
```

---

# 🧠 AI Workflow

The application leverages OpenAI to transform raw news articles into a professional newsletter.

Workflow:

```text
Fetch Latest News

      ↓

Collect Articles

      ↓

Send Articles to OpenAI

      ↓

Generate Executive Summary

      ↓

Generate Article Summaries

      ↓

Generate Key Insights

      ↓

Generate Final Newsletter
```

---

# 🗄 Database

The project uses **SQLite** to store application data.

The database contains subscriber information, newsletter history, scheduler configuration, and application settings.

### Example Tables

#### Subscribers

| Field | Description |
|-------|-------------|
| id | Unique Subscriber ID |
| name | Subscriber Name |
| email | Email Address |
| created_at | Subscription Date |

---

#### Newsletter History

| Field | Description |
|-------|-------------|
| id | Newsletter ID |
| title | Newsletter Title |
| generated_at | Date & Time |
| pdf_path | PDF Location |
| status | Delivery Status |

---

# 🔐 Authentication

The application provides a simple administrator authentication system.

Only authenticated administrators can access:

- Dashboard
- Manual Newsletter Generation
- Scheduler
- Subscribers
- History
- Settings

Authentication Flow

```text
Open Application

      ↓

  Login Page

      ↓

Validate Username & Password

      ↓

  Dashboard

      ↓

    Logout

      ↓

Session Destroyed
```

---

# 📝 Prompt Engineering

The project stores prompts separately, making them easy to modify without changing the application code.

Example prompt files:

```text
prompts/

├── news_query.txt

└── newsletter_prompt.txt
```

This approach improves maintainability and allows quick customization of AI-generated content.

---

# 📂 Generated Files

Generated newsletters and PDFs are organized automatically.

```text
generated/

├── newsletters/

└── pdfs/
```

This keeps all generated content well organized and easy to access.

---

# ⚠ Error Handling

The application includes centralized error handling to improve reliability.

Handled scenarios include:

- Invalid API Keys
- No News Available
- OpenAI API Errors
- PDF Generation Failures
- Email Sending Failures
- SMTP Authentication Errors
- Database Errors
- Network Connectivity Issues

Meaningful error messages are displayed to users while detailed logs are stored for debugging.

---

# 📋 Logging

The system maintains application logs for monitoring and troubleshooting.

Typical logged events include:

- User Login
- Newsletter Generation
- PDF Creation
- Email Delivery
- Scheduler Execution
- API Requests
- Errors & Warnings

Logs are stored in:

```text
logs/
```

This makes debugging and maintenance easier during development and production.

---
# 🚀 Future Enhancements

The project has been designed with scalability in mind. Some possible future improvements include:

- 🔐 User email verification
- 👤 Multi-admin authentication
- 👥 Role-based access control
- 🌐 Multiple newsletter categories
  - Artificial Intelligence
  - Machine Learning
  - Data Science
  - Python
  - Cloud Computing
  - Cybersecurity
- 🌍 Multi-language newsletters
- 🎨 Newsletter templates and themes
- 📊 Analytics Dashboard
  - Email open rate
  - Click rate
  - Subscriber growth
- ☁ Cloud storage for generated PDFs
- 🐳 Docker deployment
- ☸ Kubernetes deployment
- 🔄 CI/CD pipeline
- 📱 Mobile responsive UI
- 🔔 Email verification and unsubscribe functionality
- 🤖 AI-generated cover images for newsletters
- 📡 Additional news providers

---

# 💼 Real-World Applications

This project can be adapted for many domains beyond AI news.

Examples include:

- 📰 AI & Technology Newsletters
- 💻 Company Internal Newsletters
- 🏫 University Research Updates
- 🏢 Corporate Weekly Reports
- 📈 Financial Market News
- 🏥 Healthcare Newsletters
- ⚽ Sports News Summaries
- 🎓 Educational Content Distribution
- 📚 Research Paper Summaries
- 🌐 Industry Trend Reports

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

- Large Language Models (LLMs)
- OpenAI API Integration
- Prompt Engineering
- Tavily Search API
- Streamlit Application Development
- SQLite Database Management
- APScheduler Automation
- SMTP Email Integration
- ReportLab PDF Generation
- Environment Management using **uv**
- Modular Python Architecture
- Logging & Error Handling
- Production-style Project Organization

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve this project:

1. Fork the repository.
2. Create a new feature branch.

```bash
git checkout -b feature/your-feature
```

3. Commit your changes.

```bash
git commit -m "Add your feature"
```

4. Push the branch.

```bash
git push origin feature/your-feature
```

5. Open a Pull Request.

---

# ⭐ Support

If you found this project helpful:

- ⭐ Star this repository
- 🍴 Fork the project
- 🛠 Contribute improvements
- 📢 Share it with others

Your support helps improve and maintain the project.

---

# 📜 License

This project is licensed under the **MIT License**.

See the `LICENSE` file for more information.

---

# 🙏 Acknowledgements

Special thanks to the open-source tools and communities that made this project possible.

- OpenAI
- Tavily Search API
- Streamlit
- ReportLab
- APScheduler
- SQLite
- Python
- uv

---

# 👨‍💻 Author

**Mahesh M S**

AI | Machine Learning | Deep Learning | NLP | Generative AI | Agentic AI

GitHub:

https://github.com/maheshmsgowda58

---

# ⭐ If You Like This Project...

Please consider giving this repository a **Star ⭐**.

It helps others discover the project and motivates future improvements.

---

<p align="center">

**Made with ❤️ using Python, Streamlit, OpenAI, Tavily, ReportLab, APScheduler, SQLite and uv**

</p>