# System Architecture

## High Level Architecture

```text
+---------------------+
|   HR Admin Portal   |
+---------------------+
           |
           |
           v
+---------------------+
|    API Gateway      |
+---------------------+
           |
           |
           v
+---------------------+
|    AWS Lambda       |
+---------------------+
      |      |      |
      |      |      |
      v      v      v
+---------+ +---------+ +---------+
|DynamoDB | |   SES   | |   S3    |
+---------+ +---------+ +---------+
      |
      v
+---------------------+
| Employee Portal     |
+---------------------+
```

---

# Course Assignment Flow

```text
HR Admin
   |
   v
Create Course
   |
   v
Create Quiz
   |
   v
Assign Course
   |
   v
Assignment Saved
(assignments-dev)
   |
   v
SES Email Notification
   |
   v
Employee Receives Course
```

---

# Employee Learning Flow

```text
Employee Portal
      |
      v
Load Assigned Courses
      |
      v
View Course Content
      |
      v
Load Quiz Questions
      |
      v
Submit Answers
      |
      v
Quiz Evaluation Lambda
      |
      v
Store Results
(completions-dev)
      |
      v
Update Assignment Status
      |
      v
PASSED / FAILED
```

---

# Certificate Generation Flow

```text
Quiz Passed
     |
     v
Generate Certificate Lambda
     |
     v
Generate Unique Certificate ID
     |
     v
Store Certificate in S3
     |
     v
Save Metadata
(certificates-dev)
     |
     v
Send Certificate Email
using SES
```

---

# Certificate Verification Flow

```text
User
 |
 v
GET /verify/{certificate_id}
 |
 v
Verify Lambda
 |
 v
certificates-dev
 |
 v
Valid / Invalid Response
```

---

# Dashboard Flow

```text
Dashboard
    |
    +--------------------+
    |                    |
    v                    v
assignments-dev      completions-dev
    |                    |
    +---------+----------+
              |
              v
Dashboard Metrics

- Total Employees
- Total Courses
- Passed
- Failed
- Completion Rate
```

---

# Weekly Reminder Flow

```text
EventBridge Schedule
         |
         v
Reminder Lambda
         |
         v
Find Overdue Assignments
         |
         v
SES Email Notification
         |
         v
HR Admin
```

---

# Database Design

## employees-dev

```text
PK: employee_id
```

Stores employee information.

---

## courses-dev

```text
PK: course_id
```

Stores course catalog data.

---

## quizzes-dev

```text
PK: course_id
SK: question_id
```

Stores quiz questions and hashed answers.

---

## assignments-dev

```text
PK: employee_id
SK: course_id
```

Stores assigned courses and completion status.

---

## completions-dev

```text
PK: employee_id
SK: course_id
```

Stores quiz attempts, scores, and results.

---

## certificates-dev

```text
PK: certificate_id
```

Stores generated certificate information.

---

# AWS Services Used

| Service     | Purpose                |
| ----------- | ---------------------- |
| API Gateway | REST APIs              |
| Lambda      | Business Logic         |
| DynamoDB    | Data Storage           |
| S3          | Certificate Storage    |
| SES         | Email Notifications    |
| EventBridge | Scheduled Reminders    |
| IAM         | Security & Permissions |
| CloudWatch  | Monitoring & Logs      |

---

# Security Controls

* SHA-256 hashed quiz answers
* IAM role-based permissions
* Certificate verification endpoint
* Serverless architecture
* Attempt limit enforcement
* DynamoDB access control

---

# Project Deliverables Achieved

✅ Course Catalogue Management

✅ Quiz Engine

✅ Employee Assignment Workflow

✅ Progress Tracking

✅ Skill Gap Dashboard

✅ Certificate Generation

✅ Certificate Verification

✅ SES Email Notifications

✅ EventBridge Scheduled Reminders

✅ Serverless AWS Architecture
