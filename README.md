# Cloud Operations Platform

An independent portfolio project demonstrating practical Cloud/DevOps skills: Linux, Docker, CI/CD, service monitoring, incident management, and basic security.

## 1. Architecture

```mermaid
flowchart TD
    USER[Technical Operator] --> UI[Web Dashboard]
    UI --> API[FastAPI Backend]
    
    API --> AUTH[Authentication]
    API --> DB[(SQLite Database)]
    API --> APP[Managed Services]
    
    APP --> HEALTH[Health Checks]
    HEALTH --> INCIDENT[Incident Management]
    INCIDENT --> DB
    
    subgraph Delivery Pipeline
        GH[GitHub Repo] --> CI[GitHub Actions]
        CI --> DOCKER[Docker Container]
        DOCKER --> API
    end

