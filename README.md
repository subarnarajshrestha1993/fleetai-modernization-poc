# FleetAI — Federal Fleet Modernization Proof of Concept

An independent, synthetic-data portfolio project for demonstrating Lead AI/ML Solution Architect capabilities. Not affiliated with GSA. No official GSA data, policies, systems, costs, or real vehicle records are included.

## Run on Windows (PowerShell / PyCharm terminal)

Extract the ZIP and open the FleetAI directory as your project.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 for the application and http://127.0.0.1:8000/docs for the API.
If PowerShell blocks activation, use `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000` instead.

### Optional local LLM

The app runs without an API key or LLM. To enable generation, start your own Ollama instance, download the desired model (e.g. llama3.1:8b), then set these environment variables before starting Uvicorn:

```powershell
$env:FLEETAI_OLLAMA_URL="http://127.0.0.1:11434"
$env:FLEETAI_OLLAMA_MODEL="llama3.1:8b"
```

Generation can hallucinate or change supplied facts; use the cited evidence, not the generated answer alone. Do not provide sensitive data. This integration was not exercised during packaging.

## Architecture

Browser → FastAPI → deterministic specialized-route orchestration → structured fleet tools / local TF-IDF policy retrieval / logistic regression → optional Ollama → Pydantic structured response. The UI exposes fleet inventory, risk distribution, utilization and operating costs, model evaluation, and a read-only assistant. The synthetic demonstration maintenance-risk label is derived from simulated factors; the train/holdout split tests the synthetic relationship only, not real-world forecasting.

| Area | Current POC | Production next step |
|---|---|---|
| Discovery | Four demo use cases | Interview fleet managers, finance, maintenance, security and program owners; agree on baseline and KPI definitions |
| Data | 120 synthetic fleet records | Authorized data agreements, quality checks, ingestion, provenance, database, retention |
| Agent orchestration | Rules route to four specialized functions | Evaluate graph orchestration against simpler routing; bounded tools, budgets, handoffs |
| RAG | TF-IDF over four fictional policy snippets | Use versioned, approved documents, hybrid retrieval, access control, source-linked citations |
| ML | Logistic regression, synthetic sample and holdout, ROC AUC/Brier | Time-based validation against actual outcomes, calibration, subgroup checks, monitoring |
| Memory | Stateless requests | Tenant-isolated storage only when justified |
| Voice/vision | Not implemented | Evaluate accessible voice UI and vehicle-condition image use cases |
| Security | Read-only APIs, non-root Docker and Kubernetes examples | OIDC/RBAC, TLS, secret manager, network policies, SBOM, SAST/DAST, approved threat model |
| Observability | In-process Prometheus-format aggregate request/error/duration counters | Collect service metrics/logs/traces, add dashboards and alerts |
| Deployment | Dockerfile, CI build/test, K8s and namespace Terraform samples | Approved cloud environment, registry, IaC, deployment pipeline, rollback |
| Governance | Clear synthetic and review-required labels | Formal data/model governance, ATO process where applicable |

## 15-step roadmap

1. Discover objectives: maintenance workload, availability, utilization, operating cost, compliance.
2. Define Pydantic input/output and data-quality contracts.
3. Define prompts and tool protocols; constrain access and guard against injection.
4. Connect authorized read-only fleet data APIs.
5. Evaluate specialized-agent orchestration; keep workflow as simple as practical.
6. Add retrieval with approved policy sources; use memory only if needed.
7. Prototype optional voice and image workflows when justified.
8. Structure results with sources, evidence, uncertainty and human review.
9. Deliver usable dashboard and API.
10. Evaluate data quality, retrieval, model calibration, answer accuracy, latency, and security.
11. Containerize.
12. Provision approved infrastructure through reviewed Terraform.
13. Automate tests, scans, approvals and deployment with CI/CD.
14. Deploy and validate Kubernetes health, resources, scaling and rollback.
15. Implement identity, least privilege, security monitoring, observability and governance.

## Candidate success criteria (targets for discovery, not achieved results)

- Reduce manual prioritization time by 25% versus an agreed baseline.
- Increase precision of inspection prioritization compared with a rules-only baseline; agree target after reviewing historical records.
- Achieve at least 95% source-supported responses on an approved answer set.
- Measure p95 latency, system availability, cost per request and false-negative risk before defining service-level objectives.
- Require human review before any real operational action.

## Tests

```powershell
python -m unittest discover -s tests -v
```

API tests cover health, totals and risk bounds, routing, input validation, the UI response, and metrics. No actual fleet-data evaluation or end-to-end browser test was performed.

## Container

```bash
docker build -t fleetai:demo .
docker run --rm -p 127.0.0.1:8000:8000 fleetai:demo
```

## Kubernetes (optional local cluster)

Build/load the image into your selected local cluster (e.g. kind load docker-image fleetai:demo), then:

```bash
kubectl create namespace fleetai-demo
kubectl apply -n fleetai-demo -f infra/k8s/deployment.yaml
kubectl -n fleetai-demo port-forward svc/fleetai 8000:8000
```

Instead of manually creating a namespace, the provided Terraform example can provision only that namespace in an existing cluster. Verify your kubeconfig context and inspect the plan before applying. It does not create a cloud account, managed cluster, network or database. Do not expose the unauthenticated demo publicly. Container, CI, Terraform and Kubernetes manifests are provided as starting examples; they were not executed here.

## GitHub

Create an empty public or private repository named fleetai-modernization-poc. Do not upload government or employer material.

```bash
git init
git add .
git commit -m "Initial FleetAI synthetic modernization prototype"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/fleetai-modernization-poc.git
git push -u origin main
```

The included GitHub Actions workflow runs unit tests and builds the Docker image; it does not deploy.

## Limitations

This is a local proof of concept. Routing is deterministic, not a true multi-agent LLM framework. Data and retrieval documents are synthetic, in-memory and read-only. The optional LLM path is not validated. No authentication, official data integration, cloud deployment, production monitoring collector, or authorization to operate is included. Do not use for operational decisions.
