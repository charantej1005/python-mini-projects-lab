# Python Mini Projects Lab

A beginner-friendly Streamlit portfolio containing:

1. **Student Management System** — SQLite CRUD, search, update and delete.
2. **Personal Expense Tracker** — expense records, totals, category summaries and CSV export.
3. **Python Quiz Application** — multiple-choice questions, score calculation and explanations.
4. **Automatic File Organizer** — upload files, categorize by extension and download an organized ZIP.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy free with Streamlit Community Cloud

1. Sign in to GitHub and create a repository (public is simplest for a portfolio).
2. Upload `app.py`, `requirements.txt`, and this README.
3. Go to https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose your repository and branch, set main file to `app.py`, then deploy.
5. Follow the official guide: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app

## Important limitations

The student and expense tools use a local SQLite database. Free hosted environments may restart or replace local files, so this demo database is not guaranteed to persist. Do not store sensitive or important records. For durable multi-user data, connect a managed database and configure credentials with the hosting provider's secrets/environment variables.

The file organizer works on files uploaded in the browser and returns a ZIP. Browser applications cannot silently access or reorganize a visitor's computer files.

## Portfolio description (use after testing)

**Python Mini Projects Lab | Python, Streamlit, SQLite**
- Built an interactive portfolio demonstrating CRUD operations, SQL aggregation, quiz scoring and file organization.
- Implemented student and expense management using SQLite and parameterized SQL queries.
- Created an interactive quiz with answer validation and explanations.
- Developed a browser-based file organizer that categorizes uploaded files and packages them into a ZIP archive.
