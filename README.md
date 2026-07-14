# Shortly — URL Shortener

A full-stack URL shortener built with Python, FastAPI, and AWS.
Live at: https://d3s1qmzc6icpyj.cloudfront.net

## Features
- Shorten any URL instantly
- User authentication with AWS Cognito
- Personal dashboard to manage and track links
- Click count tracking per link
- Delete links anytime

## Tech Stack

### Backend
- Python 3.10
- FastAPI
- AWS Lambda (serverless)
- AWS API Gateway
- AWS DynamoDB

### Frontend
- HTML, CSS, JavaScript
- AWS S3 (static hosting)
- AWS CloudFront (CDN + HTTPS)

### Auth
- AWS Cognito (signup, login, JWT tokens)

## Architecture
User → CloudFront → S3 (frontend)
User → API Gateway → Lambda → FastAPI → DynamoDB
User login → AWS Cognito

## Local Development

```bash
# Clone the repo
git clone https://github.com/Yuvasaiteja25/url-shortener.git
cd url-shortener

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run locally
uvicorn app.main:app --reload
```

## What I Learned
- Building REST APIs with FastAPI
- Serverless deployment with AWS Lambda
- NoSQL database design with DynamoDB
- User authentication with JWT tokens
- Frontend hosting with S3 and CloudFront
- System design — HLD and LLD
