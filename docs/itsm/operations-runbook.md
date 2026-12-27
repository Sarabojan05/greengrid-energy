# GreenGrid Energy – ITSM Operations Runbook

## 1. Purpose

This runbook defines operational procedures for monitoring, incident response, problem management, and controlled changes for the GreenGrid Energy application hosted on AWS.

## 2. Service Overview

- Application: GreenGrid Energy Solar Farm Operations Portal
- Platform: AWS EC2
- Region: ap-south-1
- Deployment: Docker
- Web proxy: Nginx
- Infrastructure management: Terraform
- Configuration management: Ansible
- Monitoring: Amazon CloudWatch
- Application health endpoint: /health

## 3. Incident Management

### Incident: Application unavailable

**Detection:** Application health endpoint fails or users cannot access the portal.

**Priority:** High

**Response:**
1. Check EC2 instance state.
2. Check Docker container status.
3. Review application logs.
4. Check Nginx service status.
5. Verify security group and network configuration.
6. Restore service using the approved deployment procedure.
7. Verify the application homepage and /health endpoint.

**Escalation:** Escalate unresolved infrastructure or application failures to the project administrator.

### Incident: High CPU utilization

**Detection:** GreenGrid-EC2-High-CPU CloudWatch alarm.

**Response:**
1. Review EC2 CPUUtilization metrics.
2. Inspect application and system logs.
3. Identify unusual workload patterns.
4. Apply an approved corrective action.
5. Confirm the alarm returns to OK.

### Incident: EC2 status check failure

**Detection:** GreenGrid-EC2-Status-Check-Failed alarm.

**Response:**
1. Review EC2 instance status checks.
2. Inspect AWS infrastructure health.
3. Investigate operating system or network availability.
4. Escalate if recovery is unsuccessful.
5. Confirm instance health after recovery.

## 4. Problem Management

For recurring incidents:

1. Record the incident and its timestamps.
2. Review application and infrastructure logs.
3. Identify the likely underlying cause.
4. Document corrective and preventive actions.
5. Validate the proposed fix.
6. Update the runbook to prevent recurrence.

The AIOps log analyzer provides rule-based event classification and recommendations. Human review is required before remediation.

## 5. Change Management

All infrastructure and application changes must follow a controlled process.

1. Raise a change request describing the purpose and scope.
2. Assess service impact and risks.
3. Back up relevant configuration and state.
4. Test changes in a suitable environment.
5. Obtain approval before production deployment.
6. Apply changes using version-controlled Terraform, Ansible, or application deployment procedures.
7. Verify application health and monitoring alarms.
8. Record the outcome and rollback details.

## 6. Rollback Procedure

If a deployment causes a service failure:

1. Stop further deployment activity.
2. Identify the last known working application version.
3. Restore the approved previous version or configuration.
4. Verify Docker, Nginx, and application health.
5. Confirm CloudWatch alarm status.
6. Record the rollback and incident details.

## 7. Monitoring and Review

- Review CPU and EC2 status-check alarms.
- Review application logs for HTTP errors.
- Review AIOps analysis reports.
- Review AWS resource inventory and cost reports.
- Investigate unexpected resource usage.
- Conduct periodic operational reviews.

## 8. Evidence and Records

Related project evidence is maintained in:

- monitoring/aiops/reports/incident-report.json
- monitoring/finops/reports/finops-report.md
- CloudWatch alarm screenshots
- Deployment and CI/CD evidence

## 9. Approval and Ownership

Project: GreenGrid Energy

Operational owner: Project administrator

Changes affecting production infrastructure require explicit approval.

This document is a project operational runbook, not evidence of a formally staffed ITSM service desk or completed real-world incident tickets.
