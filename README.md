# Student Assignment Tracker — CI/CD Mini Project

## User stories (five)
1. As a student, I want to add an assignment so that I can track my work.
2. As a student, I want to view all assignments so that I know what is pending.
3. As a student, I want to mark an assignment complete so that I can track progress.
4. As a student, I want to see completion status so that I can prioritize tasks.
5. As a student, I want to receive deadline reminders so that I do not miss submissions.

## Implemented feature
**Mark an assignment as complete.** The endpoint is:
`POST /assignments/1/complete`

Other API endpoints:
- `GET /assignments`
- `POST /assignments` with JSON body such as `{"title":"Study Docker"}`

## Run locally (Mac / Windows)
1. Install Python 3.12 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   - Mac/Linux: `python3 -m venv .venv && source .venv/bin/activate`
   - Windows PowerShell: `py -m venv .venv` then `.venv\Scripts\Activate.ps1`
4. Install packages: `pip install -r requirements.txt`
5. Run tests: `pytest -v`
6. Start app: `python app.py`
7. Open `http://localhost:5000/assignments`

## Git branch workflow
Run these commands from this folder (replace the example repository URL with your own GitHub repository URL):

```bash
git init
git add .
git commit -m "Initial assignment tracker with tests and Docker"
git branch -M main
git switch -c feature/mark-complete
git add .
git commit -m "Add mark assignment complete feature"
```

Create an empty GitHub repository, then connect and push:

```bash
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
git push -u origin feature/mark-complete
```

On GitHub, open a Pull Request from `feature/mark-complete` into `main`.
The Actions workflow runs tests and builds the Docker image automatically.
After the PR is reviewed, merge it.

## Docker
Build: `docker build -t student-assignment-tracker .`
Run: `docker run --rm -p 5000:5000 student-assignment-tracker`
Open: `http://localhost:5000/assignments`

## GitHub Actions
The workflow file is `.github/workflows/tests.yml`. It automatically:
1. Checks out the code.
2. Sets up Python.
3. Installs dependencies.
4. Runs pytest.
5. Builds the Docker image.

No GitHub secret is required for this test-and-build workflow.\n