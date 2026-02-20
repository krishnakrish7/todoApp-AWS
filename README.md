[README.md](https://github.com/user-attachments/files/25446954/README.md)
# ✅ AWS To-Do App

A fully serverless To-Do application built with AWS — no servers to manage, scales automatically, and costs nearly nothing to run.

![AWS](https://img.shields.io/badge/AWS-Serverless-orange?logo=amazon-aws)
![Lambda](https://img.shields.io/badge/Lambda-Python_3.12-yellow?logo=aws-lambda)
![DynamoDB](https://img.shields.io/badge/DynamoDB-Database-blue?logo=amazon-dynamodb)

---

## 🚀 Features

- ✅ Add new tasks
- ✅ Mark tasks as complete / incomplete
- ✅ Delete tasks
- ✅ Filter by All / Pending / Completed
- ✅ Tasks saved in the cloud (DynamoDB)
- ✅ Fully serverless — no EC2, no servers
- ✅ Hosted on S3 with public URL

---

## 🏗️ Architecture

```
Browser (HTML/CSS/JS)
        ↕
   API Gateway (REST API)
        ↕
   AWS Lambda Functions
   ┌──────────────────┐
   │ todo_getTasks    │  ← GET  /tasks
   │ todo_addTask     │  ← POST /tasks
   │ todo_completeTask│  ← PUT  /tasks/{taskId}
   │ todo_deleteTask  │  ← DELETE /tasks/{taskId}
   └──────────────────┘
        ↕
     DynamoDB
   (TodoTasks table)

Frontend hosted on AWS S3
```

---

## 📦 AWS Services Used

| Service | Purpose |
|---|---|
| **AWS Lambda** | Backend logic (add, get, complete, delete tasks) |
| **Amazon DynamoDB** | NoSQL cloud database to store tasks |
| **API Gateway** | REST API connecting frontend to Lambda |
| **Amazon S3** | Hosts the frontend HTML file |

---

## 📁 Project Structure

```
todo-app-aws/
│
├── index.html                  # Frontend — full working UI
│
├── lambda/
│   ├── todo_getTasks.py        # GET  /tasks — fetch all tasks
│   ├── todo_addTask.py         # POST /tasks — add a new task
│   ├── todo_completeTask.py    # PUT  /tasks/{taskId} — toggle complete
│   └── todo_deleteTask.py      # DELETE /tasks/{taskId} — delete task
│
└── README.md
```

---

## 🛠️ Setup Guide

### Prerequisites
- AWS Account (free tier works)
- Basic knowledge of AWS Console

---

### Step 1 — DynamoDB

1. Go to **DynamoDB → Create Table**
2. Table name: `TodoTasks`
3. Partition key: `taskId` (String)
4. Click **Create table**

---

### Step 2 — IAM Role

1. Go to **IAM → Roles → Create Role → Lambda**
2. Attach policies:
   - `AmazonDynamoDBFullAccess`
   - `CloudWatchLogsFullAccess`
3. Role name: `TodoAppLambdaRole`

---

### Step 3 — Lambda Functions

For each file in the `/lambda` folder:
1. Go to **Lambda → Create Function**
2. Runtime: **Python 3.12**
3. Role: `TodoAppLambdaRole`
4. Paste the code → click **Deploy**

---

### Step 4 — API Gateway

1. Create a **REST API** named `TodoAppAPI`
2. Create resource `/tasks`:
   - `GET` → `todo_getTasks`
   - `POST` → `todo_addTask`
3. Create resource `/tasks/{taskId}`:
   - `PUT` → `todo_completeTask`
   - `DELETE` → `todo_deleteTask`
4. Enable **CORS** on both resources
5. Deploy to stage: `prod`
6. Copy your **Invoke URL**

---

### Step 5 — Frontend Setup

1. Open `index.html`
2. Find this line and replace with your API Gateway URL:
```js
const API_URL = 'https://YOUR_API_ID.execute-api.us-east-1.amazonaws.com/prod';
```

---

### Step 6 — Deploy to S3

1. Create an S3 bucket (uncheck block public access)
2. Upload `index.html`
3. Enable **Static Website Hosting**
4. Add bucket policy for public read access
5. Visit the bucket website endpoint URL 🎉

---

## 🧪 Testing

You can test Lambda functions directly in the AWS console using these test events:

**todo_addTask:**
```json
{
  "body": "{\"title\": \"Buy groceries\"}"
}
```

**todo_completeTask:**
```json
{
  "body": "{\"taskId\": \"YOUR_TASK_ID\", \"completed\": true}"
}
```

**todo_deleteTask:**
```json
{
  "body": "{\"taskId\": \"YOUR_TASK_ID\"}"
}
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---|---|
| "Failed to add task" | Check CORS is enabled on API Gateway, redeploy |
| "Failed to load tasks" | Verify API URL in `index.html` is correct |
| Lambda error | Check CloudWatch logs in Lambda → Monitor tab |
| AccessDeniedException | Verify `AmazonDynamoDBFullAccess` is on IAM role |
| Table not found | Ensure DynamoDB table is named exactly `TodoTasks` |

---

## 💡 Future Improvements

- [ ] Add user authentication with Amazon Cognito
- [ ] Add due dates for tasks
- [ ] Add task categories / tags
- [ ] Email reminders via Amazon SES
- [ ] CI/CD pipeline with AWS CodePipeline

---

## 📄 License

MIT License — free to use and modify.

---

Built with ☁️ on AWS Serverless
