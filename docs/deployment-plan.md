# AmbuLink - Cloud-Native Deployment Plan

## 1. Architecture Overview

The platform consists of a REST API developed with FastAPI and a PostgreSQL database. Docker and Docker Compose are used to containerize and run the services.

The API handles ambulance registration, status updates and location information. PostgreSQL stores ambulance records and operational data.

## 2. Deployment Environments

Three environments are proposed:

- Development: Local Docker Compose deployment for development and testing.
- Staging: A production-like environment used to validate new versions before release.
- Production: A highly available cloud environment accessible to authorized ambulance applications and operational staff.

Each environment has separate configuration and database credentials. Sensitive information is stored using environment variables or a dedicated secrets manager.

## 3. Scalability and High Availability

The platform must support more than 500 ambulances.

To achieve this:

- Deploy multiple API instances behind a load balancer.
- Use horizontal scaling to add API instances when traffic increases.
- Keep API instances stateless so requests can be distributed between them.
- Use PostgreSQL connection pooling to manage database connections efficiently.
- Use database replication and automated failover to improve database availability.
- Monitor database performance and scale resources according to workload.

For larger deployments, Kubernetes can be used to orchestrate containers, manage replicas and automatically restart unhealthy services.

Load testing must be performed to validate the system under realistic concurrent workloads before production deployment.

## 4. Monitoring and Supervision

Prometheus will collect infrastructure and application metrics, while Grafana will provide monitoring dashboards.

Important metrics include:

- API response time and request rate.
- HTTP error rate (4xx and 5xx).
- CPU and memory utilization.
- Database connections and query performance.
- Container availability and restart count.

Alerts will notify administrators when the API becomes unavailable, resource usage becomes critical or database performance degrades.

Application logs will be centralized to simplify troubleshooting and incident investigation.

## 5. Backup and Recovery Strategy

PostgreSQL backups will be automated and stored in secure, separate storage.

The proposed strategy includes:

- Daily encrypted database backups.
- PostgreSQL Write-Ahead Log (WAL) archiving for point-in-time recovery.
- Retention policies for daily and weekly backups.
- Restricted access to backup storage.
- Regular restoration tests to verify backup integrity.

Recovery objectives will be defined with the organization through Recovery Point Objective (RPO) and Recovery Time Objective (RTO).

## 6. Security Measures

- Use HTTPS/TLS to encrypt communications.
- Require authentication and role-based access control.
- Store credentials in a secrets manager.
- Run containers with non-root users.
- Apply security updates and vulnerability scanning.
- Restrict network access between services.
- Encrypt sensitive data at rest and in backups.

## Conclusion

This architecture provides a scalable and secure foundation for AmbuLink. Docker Compose is suitable for the initial prototype, while a production deployment can use Kubernetes, load balancing, PostgreSQL high availability and centralized monitoring to support more than 500 ambulances reliably.
