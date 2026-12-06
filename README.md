# IssueTracker

A full-stack issue and project management application.

Current release: <PUT_CURRENT_RELEASE_HERE>
Live demo: <PUT_LIVE_DEMO_HERE>

## Tech Stack

* **Frontend:** Next.js, TypeScript, Tailwind CSS, Axios, MobX
* **Backend:** Python, Django, Django REST Framework
* **Database:** PostgreSQL
* **Background tasks:** Celery
* **Cache / broker:** Redis
* **Testing:** pytest, pytest-django, pytest-mock
* **Code quality:** Black, isort, Flake8, ESLint, Prettier
* **Infrastructure:** Docker, Docker Compose

## Architecture

```text
Next.js
   │
   ▼
Django REST API
   │
   ├── PostgreSQL
   │
   └── Redis
         │
         ▼
      Celery
```

Django handles the API and authentication using **session-based authentication**.
Next.js handles the UI and client-side state with **MobX**.

Redis and Celery handle asynchronous tasks such as password-reset emails.

## Getting Started

### Prerequisites

* Git
* Docker Desktop

### Start the application

From the project root:

```bash
python run.py
```

The application will be available at:

```text
Frontend: http://localhost:3000
Backend:  http://localhost:8000
API:      http://localhost:8000/api/
```

Stop the application:

```bash
docker compose down
```

View logs:

```bash
docker compose logs -f
```

## Testing

Run backend tests:

```bash
docker compose exec backend pytest
```

Run backend formatting and linting:

```bash
black --check backend
isort --check-only backend
flake8 backend
```

Run frontend checks:

```bash
npm run lint
npm run format:check
```

Note: All frontend styles are AI generated or directly copied one to one from the tailwind component templates. Showcasing designs is not the primary goal of this project.

Screenshots:
<img width="1903" height="982" alt="image" src="https://github.com/user-attachments/assets/4a592797-544a-4145-a319-26ffd29e7e97" />
<img width="1901" height="939" alt="image" src="https://github.com/user-attachments/assets/4ad7e344-45e4-45fd-9489-ad4c5f553b38" />
<img width="1898" height="915" alt="image" src="https://github.com/user-attachments/assets/33b9414d-c412-4551-9536-4ecac491df98" />
<img width="1882" height="702" alt="image" src="https://github.com/user-attachments/assets/003c0228-60f0-4fa6-af30-cd1439c0c684" />
<img width="1885" height="741" alt="image" src="https://github.com/user-attachments/assets/168f9abc-d2b3-44a2-b668-1dfc37ced171" />
<img width="1906" height="859" alt="image" src="https://github.com/user-attachments/assets/3bde0205-8e90-4f7c-8fc6-5d5b9786466c" />
<img width="1896" height="801" alt="image" src="https://github.com/user-attachments/assets/385389e3-d82a-4a67-82f9-ac796f8d62ee" />
<img width="862" height="153" alt="image" src="https://github.com/user-attachments/assets/bbdc18bd-c89d-422e-bde4-323bd9d79a2e" />
<img width="1208" height="475" alt="image" src="https://github.com/user-attachments/assets/48d66e52-9db2-412c-8c15-86e9417e9da0" />
<img width="1909" height="829" alt="image" src="https://github.com/user-attachments/assets/139d1f74-1d87-4760-b7e7-b531da50cbd6" />




