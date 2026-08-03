# cloud_iam_auditor
# Automated Cloud IAM Configuration Auditor

An automated cloud infrastructure risk assessment utility engineered to execute automated security control evaluations and identify account access vulnerabilities across IaaS environments.

## 🛠️ Tech Stack & Ecosystems
- **Cloud Platform:** Amazon Web Services (AWS Architecture)
- **Language:** Python 3
- **SDK Integration:** Boto3 (AWS SDK for Python)
- **Security Baseline:** NIST SP 800-53 (Identification & Authentication Controls)

## 📌 Features & Configurations
- **Continuous Identity Scanning:** Queries cloud-native directory structures dynamically to map user access profiles.
- **Automated Policy Verification:** Checks user parameters against modern enterprise authentication policies, flagging critical vulnerabilities such as accounts missing Multi-Factor Authentication (MFA).
- **Access Key Auditing:** Tracks exposure vectors by auditing creation and deployment histories of system access credentials.
