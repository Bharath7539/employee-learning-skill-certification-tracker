# Employee Learning & Skill Certification Tracker

## Overview

Employee Learning & Skill Certification Tracker is a serverless Learning Management System (LMS) built on AWS. The platform enables HR teams to create courses, assign learning paths, manage quizzes, track employee progress, generate certificates, and identify skill gaps across departments.

The application follows a serverless architecture using AWS Lambda, API Gateway, DynamoDB, S3, SES, and EventBridge.

---

## Features

### HR Admin Portal

* HR Login
* Course Management
* Quiz Management
* Employee Course Assignment
* Progress Monitoring
* Certificate Management
* Skill Gap Dashboard

### Employee Portal

* View Assigned Courses
* Access Learning Materials
* Attempt Quizzes
* View Completion Status
* Download Certificates

### Quiz Engine

* Multiple Choice Questions (MCQ)
* SHA-256 Hashed Answers
* Automatic Grading
* Pass/Fail Evaluation
* Attempt Limit Enforcement

### Certificate Management

* Automatic Certificate Generation
* Certificate Storage in Amazon S3
* Unique Certificate IDs
* Certificate Verification API

### Reporting & Dashboard

* Employee Progress Tracking
* Completion Statistics
* Course Status Monitoring
* Skill Gap Analysis
* Weekly Reminder Notifications

---

## Architecture

```text
Frontend
    |
    v
API Gateway
    |
    v
AWS Lambda
    |
    +-------------------+
    |                   |
    v                   v
DynamoDB              Amazon S3
    |                   |
    v                   v
Employee Data      Certificates

SES
 |
 v
Email Notifications

EventBridge
 |
 v
Scheduled Reminder Jobs
```

---

## AWS Services Used

* AWS Lambda
* Amazon API Gateway
* Amazon DynamoDB
* Amazon S3
* Amazon SES
* Amazon EventBridge
* AWS IAM
* Amazon CloudWatch

---

## DynamoDB Tables

### employees-dev

Stores employee records.

### courses-dev

Stores course information.

### quizzes-dev

Stores quiz questions and answer hashes.

### assignments-dev

Stores employee course assignments.

### completions-dev

Stores quiz results and completion status.

### certificates-dev

Stores certificate information and verification data.

---

## API Endpoints

### Course APIs

```text
POST /courses
GET  /courses
```

### Quiz APIs

```text
POST /quizzes
GET  /quizzes/{course_id}
POST /quiz/submit
```

### Assignment APIs

```text
POST /assign-course
GET  /assignments/{employee_id}
```

### Certificate APIs

```text
POST /generate-certificate
GET  /verify/{certificate_id}
GET  /certificates
```

### Dashboard APIs

```text
GET /dashboard
GET /progress
```

---

## Project Workflow

### HR Workflow

1. Create Course
2. Create Quiz
3. Assign Course to Employee
4. Monitor Employee Progress
5. Review Skill Gap Dashboard
6. Verify Certificates

### Employee Workflow

1. Login to Employee Portal
2. View Assigned Courses
3. Complete Learning Content
4. Attempt Quiz
5. Receive Result
6. Generate Certificate
7. Download Certificate

---

## Security Features

* SHA-256 Answer Hashing
* Role-Based Access Design
* AWS IAM Permissions
* Serverless Architecture
* Certificate Verification Mechanism

---

## Future Enhancements

* AWS Cognito Authentication
* Role-Based Access Control (RBAC)
* Department-Based Assignments
* Advanced Analytics Dashboard
* Learning Recommendations
* Mobile Responsive Interface
* Infrastructure as Code (Terraform / CloudFormation)

---

## Repository Structure

```text
employee-learning-skill-certification-tracker/

├── frontend/
├── lambda/
├── docs/
├── infrastructure/
├── README.md
├── architecture.md
└── .gitignore
```

---

## Learning Outcomes

This project demonstrates practical experience with:

* Serverless Application Development
* REST API Design
* AWS Cloud Services
* Event-Driven Architecture
* NoSQL Database Design
* Cloud Security Best Practices
* Application Support & Troubleshooting
* Technical Documentation

---

## License

This project is intended for educational, portfolio, and demonstration purposes.
