

\# GUFFO-Brain

\## Local Development Setup



\## 1. Purpose



This guide explains how to prepare a local development environment for GUFFO-Brain.



The instructions target Windows development using PowerShell.



\## 2. Prerequisites



Install the following tools:



\- Git

\- Python 3.12 or a compatible supported version

\- Node.js LTS

\- npm

\- PostgreSQL

\- Docker Desktop

\- Visual Studio Code



Verify installations:



```powershell

git --version

python --version

node --version

npm --version

docker --version

```



\## 3. Clone the Repository



```powershell

git clone https://github.com/Sumeet0905/GUFFO-Brain.git

cd GUFFO-Brain

```



\## 4. Environment Configuration



```powershell

Copy-Item .env.example .env

```



Never commit `.env`.



\## 5. Backend Setup



```powershell

cd apps/backend

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies after backend configuration is established.



\## 6. Frontend Setup



```powershell

cd apps/frontend

npm install

cd ..\\..

```



\## 7. PostgreSQL Setup



Create the local database and user using `.env` configuration.



\- Database: `guffo\_brain`

\- User: `guffo\_user`



\## 8. Docker Setup



Docker configuration will be maintained under `infra/docker/`.



Startup commands will be added after Docker Compose configuration is implemented.



\## 9. Expected Application Endpoints



\- Backend: http://localhost:8000

\- API documentation: http://localhost:8000/docs

\- Frontend: http://localhost:3000



These endpoints are planned, not yet implemented.



\## 10. Verification



A successful setup will eventually allow developers to start the applications, connect PostgreSQL, access health endpoints and run automated tests.



\## 11. Troubleshooting



\### Python virtual environment activation fails



```powershell

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

```



\### PostgreSQL connection fails



Check the service, database, credentials, port and DATABASE\_URL.



\### Frontend dependencies fail



Check Node.js, npm, network connectivity and package configuration.



\### Docker commands fail



Ensure Docker Desktop is installed and running.



\## 12. Security Notes



\- Never commit secrets.

\- Never share local `.env` files.

\- Use synthetic customer data during development.

\- Do not use production credentials locally.

\- Keep dependencies updated.

\- Review external integrations before enabling them.

