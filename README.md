# about me
Name:- Yashraj Nagraj Chavan
Batch:- AWS with Python batch 2
College name:- Zeal college of engineering and research, pune
Department name:- B.E. Electronics and Computer engineering

# 🌍 AI Tourism Guide

An AI-powered tourism assistant that helps travellers discover places, explore destinations, and receive travel recommendations through an interactive web application.

The project uses **Google Gemini AI** to generate tourism recommendations and **AWS services** to provide backend processing, voice responses, and query logging.

## 🚀 Project Overview

The AI Tourism Guide provides information about tourist destinations based on user queries. Users can enter a location or travel-related question and receive AI-generated recommendations, including:

- Places to visit
- Distance information
- Entry fee information
- Travel tips and suggestions
- Audio responses for a better user experience

The system is designed to make travel planning easier, faster, and more interactive.

## ✨ Key Features

- **AI-Powered Recommendations:** Uses Google Gemini API to generate tourism-related responses.
- **Voice Output:** AWS Polly converts AI-generated text into speech.
- **Audio Storage:** Generated audio files are stored in Amazon S3.
- **Query Logging:** User queries and AI responses are stored in Amazon DynamoDB.
- **Web Interface:** Simple and responsive frontend for interacting with the AI assistant.
- **Serverless Backend:** AWS Lambda processes user requests without managing servers.

## 🏗️ System Architecture

```text
        User
         |
         v
   Web Application
    (HTML, CSS, JS)
         |
         v
    Amazon S3
  (Static Website)
         |
         v
    API Gateway
         |
         v
    AWS Lambda
         |
    +----+---------+
    |              |
    v              v
 Google Gemini   Amazon Polly
    AI              |
    |               v
    |           Amazon S3
    |          (Audio Files)
    |
    v
  AI Response
    |
    v
 Amazon DynamoDB
 (Tourism Logs)
```

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- AWS Lambda
- API Gateway

### Artificial Intelligence
- Google Gemini API (`gemini-2.5-flash`)

### AWS Services
- Amazon S3 – Static website hosting and audio storage
- AWS Lambda – Backend execution
- Amazon API Gateway – API communication
- Amazon Polly – Text-to-speech conversion
- Amazon DynamoDB – Query and response storage
- Amazon CloudWatch – Monitoring and logs

## 📂 Project Structure

```text
AI-Tourism-Guide/
│
├── index.html
│
├── lambda/
│   └── lambda_function.py
│
├── screenshots/
│
├── README.md
│
└── .gitignore
```

*Note: The Lambda source file and screenshots should be added to the repository if you want to share them.*

## ⚙️ How It Works

1. The user opens the AI Tourism Guide website.
2. The user enters a tourism-related question.
3. The frontend sends the request to Amazon API Gateway.
4. API Gateway invokes the AWS Lambda function.
5. Lambda sends the user's query to Google Gemini API.
6. Gemini generates a tourism-related response.
7. AWS Polly converts part of the response into speech.
8. The generated audio file is stored in Amazon S3.
9. The user receives the AI response and audio URL.
10. The query and response are stored in Amazon DynamoDB.

## 🔧 AWS Configuration

The following AWS resources are required:

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Host frontend and store audio |
| AWS Lambda | Execute backend Python code |
| API Gateway | Connect frontend with Lambda |
| Amazon Polly | Generate speech |
| Amazon DynamoDB | Store tourism logs |
| CloudWatch | Monitor Lambda execution |

### Lambda Environment Variables

Configure the following environment variables in your Lambda function:

```text
BUCKET_NAME=your-s3-bucket-name
GEMINI_API_KEY=your-gemini-api-key
```

### DynamoDB Configuration

Create a DynamoDB table named:

```text
TourismLogs
```

Configure `LogId` as the partition key to match the Lambda code.

## ▶️ Deployment Steps

1. Create an Amazon S3 bucket.
2. Upload `index.html` to the bucket.
3. Configure static website hosting.
4. Create the AWS Lambda function using Python.
5. Configure the required Lambda environment variables.
6. Create the DynamoDB table named `TourismLogs`.
7. Configure the Lambda execution role with the required AWS permissions.
8. Create an API using Amazon API Gateway.
9. Connect the API Gateway POST method to the Lambda function.
10. Deploy the API and copy its Invoke URL.
11. Add the API Gateway URL to the frontend JavaScript configuration.
12. Configure CORS and test the application.

## 🔐 Security Considerations

- Do not upload your Gemini API key to GitHub.
- Never commit AWS access keys or secret credentials.
- Use environment variables or AWS Secrets Manager for sensitive information.
- Configure appropriate IAM permissions.
- For production deployment, consider private S3 access through Amazon CloudFront instead of public bucket access.

## 🔮 Future Enhancements

- Google Maps integration for location-based navigation.
- Multilingual tourism assistance.
- Hotel and restaurant recommendations.
- Weather information for tourist destinations.
- User authentication and personalized travel history.
- Improved voice interaction.
- Travel itinerary generation.

## 🎯 Project Objective

The main objective of this project is to develop an intelligent tourism assistance system using Artificial Intelligence and AWS Cloud services to provide travellers with convenient, interactive, and accessible travel information.

## 👨‍💻 Author

**Yashraj Chavan**

AI Tourism Guide – Cloud Computing and Artificial Intelligence Project

---

⭐ If you find this project interesting, consider giving the repository a star!